#!/usr/bin/env python3
"""Extract PDF and webpage research sources into sources/text/ and write sources/MANIFEST.md.

Step 1: Unambiguously map all PDFs in sources/raw/ and configured webpage URLs to keys in references.bib.
Step 2: Route PDFs deterministically (>50 pages -> PyMuPDF blocks; <=50 pages -> Docling standard PDF pipeline),
        with FORCE_DOCLING / FORCE_PYMUPDF overrides and automatic CPU fallback on CUDA OOM.
Step 3: Fetch RFC webpages as canonical rfc-editor.org plain text and non-RFC webpages via Docling HTML.
Step 4: Write uniform text files under sources/text/<bibkey>.txt and summarize results in sources/MANIFEST.md.
"""

from __future__ import annotations

import argparse
import gc
import io
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import urlparse

import pymupdf
import requests
import torch
from docling.datamodel.backend_options import HTMLBackendOptions
from docling.datamodel.base_models import DocumentStream, InputFormat
from docling.datamodel.pipeline_options import (
    AcceleratorDevice,
    AcceleratorOptions,
    PdfPipelineOptions,
)
from docling.document_converter import (
    DocumentConverter,
    HTMLFormatOption,
    PdfFormatOption,
)
from docling_core.types.doc import ContentLayer, ImageRefMode

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BIB_PATH = PROJECT_ROOT / "references.bib"
RAW_PDF_DIR = PROJECT_ROOT / "sources" / "raw"
OUT_TEXT_DIR = PROJECT_ROOT / "sources" / "text"
MANIFEST_PATH = PROJECT_ROOT / "sources" / "MANIFEST.md"

WEBPAGE_URLS: list[str] = [
    "https://pages.nist.gov/800-63-4/sp800-63.html",
    "https://pages.nist.gov/800-63-4/sp800-63a.html",
    "https://pages.nist.gov/800-63-4/sp800-63b.html",
    "https://pages.nist.gov/800-63-4/sp800-63c.html",
    "https://datatracker.ietf.org/doc/rfc7643",
    "https://datatracker.ietf.org/doc/rfc7644",
]

# Optional overrides: specify BibTeX keys (e.g. "haberIdentityAttackVectors2024")
# or PDF filenames (e.g. "haberIdentityAttackVectors2024.pdf").
FORCE_DOCLING: list[str] = []
FORCE_PYMUPDF: list[str] = []

PAGE_COUNT_THRESHOLD = 50
LOW_TEXT_CHAR_THRESHOLD = 50
MIN_WEBPAGE_CHAR_THRESHOLD = 500
DOCLING_BATCH_SIZE = 1
HTTP_TIMEOUT_SECONDS = 30
USER_AGENT = "research-essay-source-extractor/1.0"

RFC_URL_RE = re.compile(
    r"^https?://(?:datatracker\.ietf\.org/doc/|www\.rfc-editor\.org/(?:rfc|info)/)rfc(\d+)/?$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class BibEntry:
    """Minimal BibTeX entry metadata required for unambiguous source key mapping."""

    key: str
    entry_type: str
    url: str | None
    file_basenames: tuple[str, ...]


@dataclass(frozen=True)
class MappedPdf:
    """Resolved PDF source paired with its BibTeX key."""

    bibkey: str
    path: Path


@dataclass(frozen=True)
class MappedWebpage:
    """Resolved webpage URL paired with its BibTeX key."""

    bibkey: str
    url: str


@dataclass(frozen=True)
class ManifestRow:
    """One row in sources/MANIFEST.md."""

    bibkey: str
    source: str
    extractor: str
    pages: str
    has_toc: str
    has_page_labels: str
    low_text_pages: str
    notes: str


def _skip_ws_and_comments(text: str, idx: int) -> int:
    n = len(text)
    while idx < n:
        if text[idx].isspace():
            idx += 1
        elif text[idx] == "%":
            nl = text.find("\n", idx)
            idx = n if nl == -1 else nl + 1
        else:
            break
    return idx


def _read_balanced(text: str, idx: int, open_ch: str, close_ch: str) -> tuple[str, int]:
    depth = 1
    idx += 1
    start = idx
    n = len(text)
    while idx < n and depth > 0:
        ch = text[idx]
        if ch == "\\" and idx + 1 < n:
            idx += 2
            continue
        if ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return text[start:idx], idx + 1
        idx += 1
    raise ValueError(f"Unclosed {open_ch}...{close_ch} block in BibTeX file")


def _read_field_value(text: str, idx: int) -> tuple[str, int]:
    """Read a BibTeX field value (supports concatenated {...}, \"...\", or bare tokens)."""
    n = len(text)
    parts: list[str] = []
    while idx < n:
        idx = _skip_ws_and_comments(text, idx)
        if idx >= n or text[idx] in (",", "}", ")"):
            break
        ch = text[idx]
        if ch == "{":
            val, idx = _read_balanced(text, idx, "{", "}")
            parts.append(val)
        elif ch == '"':
            idx += 1
            buf: list[str] = []
            while idx < n:
                if text[idx] == "\\" and idx + 1 < n:
                    buf.append(text[idx : idx + 2])
                    idx += 2
                elif text[idx] == '"':
                    idx += 1
                    break
                else:
                    buf.append(text[idx])
                    idx += 1
            parts.append("".join(buf))
        else:
            start = idx
            while idx < n and text[idx] not in (",", "}", ")", "#", "\r", "\n"):
                idx += 1
            parts.append(text[start:idx].strip())

        idx = _skip_ws_and_comments(text, idx)
        if idx < n and text[idx] == "#":
            idx += 1
            continue
        break
    return "".join(parts).strip(), idx


def _extract_file_basenames(raw_file_field: str | None) -> tuple[str, ...]:
    if not raw_file_field:
        return ()
    basenames: list[str] = []
    for item in raw_file_field.split(";"):
        item = item.strip()
        if not item:
            continue
        # Handle Zotero-style `description:path:mime` while preserving Windows `C:\...` drive colons.
        if ":" in item and not re.match(r"^[A-Za-z]:[\\/]", item):
            segments = item.split(":")
            if len(segments) >= 2:
                candidate = segments[1].strip()
                if candidate:
                    item = candidate
        name = Path(item.replace("\\", "/")).name
        if name:
            basenames.append(name)
    return tuple(dict.fromkeys(basenames))


def parse_bib_entries(bib_path: Path) -> dict[str, BibEntry]:
    """Parse entries from a BibTeX/BibLaTeX file keyed by citation key."""
    text = bib_path.read_text(encoding="utf-8")
    entries: dict[str, BibEntry] = {}
    idx = 0
    n = len(text)

    while idx < n:
        at_idx = text.find("@", idx)
        if at_idx == -1:
            break
        # Ignore comment lines starting with %
        line_start = text.rfind("\n", 0, at_idx) + 1
        if "%" in text[line_start:at_idx]:
            idx = at_idx + 1
            continue

        cur = at_idx + 1
        while cur < n and (text[cur].isalpha() or text[cur] in "_-"):
            cur += 1
        entry_type = text[at_idx + 1 : cur].strip().lower()
        cur = _skip_ws_and_comments(text, cur)
        if cur >= n or text[cur] not in ("{", "("):
            idx = at_idx + 1
            continue

        open_ch = text[cur]
        close_ch = "}" if open_ch == "{" else ")"
        body, next_idx = _read_balanced(text, cur, open_ch, close_ch)
        idx = next_idx

        if entry_type in {"comment", "preamble", "string"}:
            continue

        comma_idx = body.find(",")
        if comma_idx == -1:
            continue
        key = body[:comma_idx].strip()
        if not key:
            continue

        fields: dict[str, str] = {}
        f_idx = comma_idx + 1
        b_len = len(body)
        while f_idx < b_len:
            f_idx = _skip_ws_and_comments(body, f_idx)
            if f_idx >= b_len:
                break
            if body[f_idx] == ",":
                f_idx += 1
                continue
            eq_idx = body.find("=", f_idx)
            if eq_idx == -1:
                break
            field_name = body[f_idx:eq_idx].strip().lower()
            val, f_idx = _read_field_value(body, eq_idx + 1)
            if field_name:
                fields[field_name] = val

        if key in entries:
            raise ValueError(f"Duplicate BibTeX key in {bib_path}: {key}")

        entries[key] = BibEntry(
            key=key,
            entry_type=entry_type,
            url=fields.get("url") or None,
            file_basenames=_extract_file_basenames(fields.get("file")),
        )

    return entries


def _normalize_url(url: str) -> str:
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()
    path = parsed.path.rstrip("/")
    query = f"?{parsed.query}" if parsed.query else ""
    return f"{scheme}://{netloc}{path}{query}"


def resolve_sources(
    entries: dict[str, BibEntry],
    raw_pdf_dir: Path,
    webpage_urls: Iterable[str],
) -> tuple[list[MappedPdf], list[MappedWebpage]]:
    """Match every PDF and webpage URL unambiguously to a BibTeX key or exit."""
    if not raw_pdf_dir.is_dir():
        raise FileNotFoundError(f"Raw PDF directory not found: {raw_pdf_dir}")

    pdf_paths = sorted(raw_pdf_dir.glob("*.pdf"))
    unmatched_or_ambiguous: list[str] = []
    mapped_pdfs: list[MappedPdf] = []
    mapped_webpages: list[MappedWebpage] = []

    for pdf_path in pdf_paths:
        matches = [
            entry.key
            for entry in entries.values()
            if entry.key == pdf_path.stem or pdf_path.name in entry.file_basenames
        ]
        if len(matches) == 1:
            mapped_pdfs.append(MappedPdf(bibkey=matches[0], path=pdf_path))
        elif len(matches) == 0:
            unmatched_or_ambiguous.append(f"PDF unmatched: {pdf_path.name}")
        else:
            unmatched_or_ambiguous.append(
                f"PDF ambiguous ({', '.join(matches)}): {pdf_path.name}"
            )

    for url in webpage_urls:
        exact_matches = [
            entry.key for entry in entries.values() if entry.url and entry.url.strip() == url
        ]
        matches = exact_matches
        if not matches:
            norm_target = _normalize_url(url)
            matches = [
                entry.key
                for entry in entries.values()
                if entry.url and _normalize_url(entry.url) == norm_target
            ]
        if len(matches) == 1:
            mapped_webpages.append(MappedWebpage(bibkey=matches[0], url=url))
        elif len(matches) == 0:
            unmatched_or_ambiguous.append(f"URL unmatched: {url}")
        else:
            unmatched_or_ambiguous.append(
                f"URL ambiguous ({', '.join(matches)}): {url}"
            )

    seen_keys: dict[str, list[str]] = {}
    for item in mapped_pdfs:
        seen_keys.setdefault(item.bibkey, []).append(item.path.name)
    for item in mapped_webpages:
        seen_keys.setdefault(item.bibkey, []).append(item.url)
    for key, sources in seen_keys.items():
        if len(sources) > 1:
            unmatched_or_ambiguous.append(
                f"BibTeX key '{key}' matched multiple inputs: {', '.join(sources)}"
            )

    if unmatched_or_ambiguous:
        print("Key mapping failed; refusing to extract with ambiguous or unmatched sources:", file=sys.stderr)
        for msg in unmatched_or_ambiguous:
            print(f"  - {msg}", file=sys.stderr)
        sys.exit(1)

    return mapped_pdfs, mapped_webpages


def determine_pdf_extractor(mapped: MappedPdf, page_count: int) -> tuple[str, str | None]:
    """Return ('docling' | 'pymupdf', override_note_or_none)."""
    force_docling = set(FORCE_DOCLING)
    force_pymupdf = set(FORCE_PYMUPDF)
    overlap = force_docling & force_pymupdf
    if overlap:
        raise ValueError(
            f"Conflicting FORCE_DOCLING and FORCE_PYMUPDF entries: {', '.join(sorted(overlap))}"
        )

    identifiers = {mapped.bibkey, mapped.path.name}
    if identifiers & force_docling:
        return "docling", "override: FORCE_DOCLING"
    if identifiers & force_pymupdf:
        return "pymupdf", "override: FORCE_PYMUPDF"
    if page_count > PAGE_COUNT_THRESHOLD:
        return "pymupdf", None
    return "docling", None


def inspect_pdf_metadata(pdf_path: Path) -> tuple[int, list[list], list[str]]:
    """Read page count, TOC, and per-page labels from a PDF using PyMuPDF."""
    with pymupdf.open(pdf_path) as doc:
        page_count = len(doc)
        toc = doc.get_toc()
        labels = [(doc[i].get_label() or "").strip() for i in range(page_count)]
    return page_count, toc, labels


def extract_pdf_pymupdf(pdf_path: Path) -> list[str]:
    """Extract text blocks (block_type == 0) per page using PyMuPDF."""
    pages_text: list[str] = []
    with pymupdf.open(pdf_path) as doc:
        for page in doc:
            blocks = [b for b in page.get_text("blocks") if b[6] == 0]
            text = "\n\n".join(b[4].strip() for b in blocks if b[4] and b[4].strip())
            pages_text.append(text)
    return pages_text


def build_docling_pdf_converter(device: AcceleratorDevice) -> DocumentConverter:
    """Create a Docling standard PDF pipeline converter configured safely for 4 GB VRAM."""
    pipeline_options = PdfPipelineOptions(
        do_picture_description=False,
        do_picture_classification=False,
        do_chart_extraction=False,
        do_formula_enrichment=False,
        do_code_enrichment=False,
        generate_page_images=False,
        generate_picture_images=False,
        layout_batch_size=DOCLING_BATCH_SIZE,
        ocr_batch_size=DOCLING_BATCH_SIZE,
        table_batch_size=DOCLING_BATCH_SIZE,
        accelerator_options=AcceleratorOptions(device=device),
    )
    return DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)}
    )


def build_docling_html_converter() -> DocumentConverter:
    """Create a Docling HTML converter that preserves structure without fetching images."""
    backend_options = HTMLBackendOptions(
        fetch_images=False,
        enable_remote_fetch=False,
        enable_local_fetch=False,
    )
    return DocumentConverter(
        format_options={InputFormat.HTML: HTMLFormatOption(backend_options=backend_options)}
    )


def _is_cuda_oom(exc: BaseException) -> bool:
    seen: set[int] = set()
    cur: BaseException | None = exc
    while cur is not None and id(cur) not in seen:
        seen.add(id(cur))
        if isinstance(cur, torch.cuda.OutOfMemoryError):
            return True
        msg = str(cur).lower()
        if "out of memory" in msg and ("cuda" in msg or "cublas" in msg or "gpu" in msg):
            return True
        if "cublas_status_alloc_failed" in msg:
            return True
        cur = cur.__cause__ or cur.__context__
    return False


def _release_torch_memory() -> None:
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


class DoclingRunner:
    """Lazy cache for Docling PDF (CUDA/CPU) and HTML converters with OOM fallback."""

    def __init__(self) -> None:
        self._pdf_cuda: DocumentConverter | None = None
        self._pdf_cpu: DocumentConverter | None = None
        self._html: DocumentConverter | None = None

    def _get_pdf_converter(self, device: AcceleratorDevice) -> DocumentConverter:
        if device == AcceleratorDevice.CUDA:
            if self._pdf_cuda is None:
                self._pdf_cuda = build_docling_pdf_converter(AcceleratorDevice.CUDA)
            return self._pdf_cuda
        if self._pdf_cpu is None:
            self._pdf_cpu = build_docling_pdf_converter(AcceleratorDevice.CPU)
        return self._pdf_cpu

    def get_html_converter(self) -> DocumentConverter:
        if self._html is None:
            self._html = build_docling_html_converter()
        return self._html

    def extract_pdf(self, pdf_path: Path, page_count: int) -> tuple[list[str], str, bool]:
        """Extract page-by-page markdown keeping BODY + FURNITURE; falls back to CPU on CUDA OOM."""
        use_cuda = torch.cuda.is_available()
        device = AcceleratorDevice.CUDA if use_cuda else AcceleratorDevice.CPU
        oom_fallback = False

        try:
            res = self._get_pdf_converter(device).convert(pdf_path)
        except Exception as exc:
            if use_cuda and _is_cuda_oom(exc):
                print(
                    f"[WARN] CUDA OOM on {pdf_path.name}; clearing VRAM and falling back to CPU.",
                    file=sys.stderr,
                )
                _release_torch_memory()
                oom_fallback = True
                device = AcceleratorDevice.CPU
                res = self._get_pdf_converter(device).convert(pdf_path)
            else:
                raise

        doc = res.document
        pages_text: list[str] = []
        layers = {ContentLayer.BODY, ContentLayer.FURNITURE}
        for page_no in range(1, page_count + 1):
            if page_no in doc.pages:
                md = doc.export_to_markdown(
                    page_no=page_no,
                    included_content_layers=layers,
                    image_mode=ImageRefMode.PLACEHOLDER,
                    image_placeholder="",
                    escape_html=False,
                    escape_underscores=False,
                )
            else:
                md = ""
            pages_text.append(md.strip())

        del res, doc
        _release_torch_memory()

        extractor_label = (
            "docling (cpu fallback)"
            if oom_fallback
            else ("docling (cuda)" if device == AcceleratorDevice.CUDA else "docling (cpu)")
        )
        return pages_text, extractor_label, oom_fallback


def format_pdf_output(
    bibkey: str,
    toc: list[list],
    labels: list[str],
    pages_text: list[str],
) -> tuple[str, list[int]]:
    """Format uniform PDF text output and return (content, 1-based low_text_pages)."""
    sections: list[str] = []

    header_lines = [f"# Source: {bibkey}"]
    if toc:
        header_lines.append("# TOC:")
        for level, title, page_no in toc:
            indent = "  " * max(0, int(level) - 1)
            clean_title = " ".join(str(title).split())
            header_lines.append(f"{indent}- [PDF-PAGE-{page_no}] {clean_title}")
    sections.append("\n".join(header_lines))

    low_text_pages: list[int] = []
    for idx, raw_page_text in enumerate(pages_text, start=1):
        label = labels[idx - 1] if labels[idx - 1] else "NONE"
        cleaned = raw_page_text.strip()
        page_lines = [f"=== PDF-PAGE-{idx} | LABEL:{label} ==="]
        if len(cleaned) < LOW_TEXT_CHAR_THRESHOLD:
            page_lines.append("[LOW-TEXT]")
            low_text_pages.append(idx)
        if cleaned:
            page_lines.append(cleaned)
        sections.append("\n".join(page_lines))

    return "\n\n".join(sections) + "\n", low_text_pages


def canonicalize_rfc_url(url: str) -> tuple[bool, str]:
    match = RFC_URL_RE.match(url.strip())
    if match:
        rfc_num = match.group(1)
        return True, f"https://www.rfc-editor.org/rfc/rfc{rfc_num}.txt"
    return False, url


def fetch_url(url: str) -> requests.Response:
    resp = requests.get(
        url,
        timeout=HTTP_TIMEOUT_SECONDS,
        headers={"User-Agent": USER_AGENT},
    )
    resp.raise_for_status()
    return resp


def extract_webpage(
    mapped: MappedWebpage,
    docling_runner: DoclingRunner,
    out_dir: Path,
) -> ManifestRow:
    """Fetch an RFC plain-text file or convert an HTML webpage via Docling."""
    is_rfc, fetch_target = canonicalize_rfc_url(mapped.url)
    resp = fetch_url(fetch_target)

    if is_rfc:
        body_text = resp.content.decode("utf-8", errors="replace").replace("\r\n", "\n").strip("\n")
        output = (
            f"# Source: {mapped.bibkey}\n"
            f"# URL: {mapped.url}\n"
            f"# Canonical-Text-URL: {fetch_target}\n\n"
            f"{body_text}\n"
        )
        extractor = "rfc-txt"
        notes_parts = [f"canonical: {fetch_target}", f"chars={len(body_text.strip())}"]
        if len(body_text.strip()) < MIN_WEBPAGE_CHAR_THRESHOLD:
            notes_parts.append("[CHECK-JS-RENDER]")
    else:
        conv = docling_runner.get_html_converter()
        stream = DocumentStream(name=f"{mapped.bibkey}.html", stream=io.BytesIO(resp.content))
        res = conv.convert(stream)
        body_text = res.document.export_to_markdown(
            image_mode=ImageRefMode.PLACEHOLDER,
            image_placeholder="",
            escape_html=False,
            escape_underscores=False,
        ).strip()
        output = f"# Source: {mapped.bibkey}\n# URL: {mapped.url}\n\n{body_text}\n"
        extractor = "docling-html"
        notes_parts = [f"chars={len(body_text)}"]
        if len(body_text) < MIN_WEBPAGE_CHAR_THRESHOLD:
            notes_parts.insert(0, "[CHECK-JS-RENDER]")

    out_path = out_dir / f"{mapped.bibkey}.txt"
    out_path.write_text(output, encoding="utf-8")

    return ManifestRow(
        bibkey=mapped.bibkey,
        source=mapped.url,
        extractor=extractor,
        pages="-",
        has_toc="-",
        has_page_labels="-",
        low_text_pages="-",
        notes="; ".join(notes_parts),
    )


def extract_pdf(
    mapped: MappedPdf,
    docling_runner: DoclingRunner,
    out_dir: Path,
) -> ManifestRow:
    """Extract a single PDF using deterministic routing and write sources/text/<bibkey>.txt."""
    page_count, toc, labels = inspect_pdf_metadata(mapped.path)
    route, override_note = determine_pdf_extractor(mapped, page_count)

    notes_parts: list[str] = []
    if override_note:
        notes_parts.append(override_note)

    if route == "pymupdf":
        pages_text = extract_pdf_pymupdf(mapped.path)
        extractor_label = "pymupdf"
    else:
        pages_text, extractor_label, oom_fallback = docling_runner.extract_pdf(
            mapped.path, page_count
        )
        if oom_fallback:
            notes_parts.append("CUDA OOM -> CPU fallback")

    formatted_text, low_text_pages = format_pdf_output(
        mapped.bibkey, toc, labels, pages_text
    )

    out_path = out_dir / f"{mapped.bibkey}.txt"
    out_path.write_text(formatted_text, encoding="utf-8")

    labeled_count = sum(1 for lbl in labels if lbl)
    has_toc = f"yes ({len(toc)})" if toc else "no"
    has_page_labels = f"yes ({labeled_count}/{page_count})" if labeled_count else "no"
    low_text_str = (
        f"{len(low_text_pages)} ({', '.join(map(str, low_text_pages))})"
        if low_text_pages
        else "0"
    )
    total_chars = sum(len(p.strip()) for p in pages_text)
    notes_parts.append(f"chars={total_chars}")

    rel_source = mapped.path.relative_to(PROJECT_ROOT).as_posix()
    return ManifestRow(
        bibkey=mapped.bibkey,
        source=rel_source,
        extractor=extractor_label,
        pages=str(page_count),
        has_toc=has_toc,
        has_page_labels=has_page_labels,
        low_text_pages=low_text_str,
        notes="; ".join(notes_parts),
    )


def _md_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def write_manifest(rows: list[ManifestRow], manifest_path: Path) -> None:
    lines = [
        "# Source Extraction Manifest",
        "",
        "| bibkey | source | extractor | pages | has_toc | has_page_labels | low_text_pages | notes |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        cells = [
            _md_cell(r.bibkey),
            _md_cell(r.source),
            _md_cell(r.extractor),
            _md_cell(r.pages),
            _md_cell(r.has_toc),
            _md_cell(r.has_page_labels),
            _md_cell(r.low_text_pages),
            _md_cell(r.notes),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract PDF and webpage sources.")
    parser.add_argument(
        "--check-keys",
        action="store_true",
        help="Verify BibTeX key mappings and PDF routing plan without extracting.",
    )
    args = parser.parse_args()

    entries = parse_bib_entries(BIB_PATH)
    mapped_pdfs, mapped_webpages = resolve_sources(entries, RAW_PDF_DIR, WEBPAGE_URLS)

    print(
        f"Mapped {len(mapped_pdfs)} PDFs and {len(mapped_webpages)} webpages "
        f"against {len(entries)} BibTeX entries."
    )

    if args.check_keys:
        for item in mapped_pdfs:
            page_count, toc, labels = inspect_pdf_metadata(item.path)
            route, note = determine_pdf_extractor(item, page_count)
            labeled = sum(1 for lbl in labels if lbl)
            print(
                f"  PDF  {item.bibkey} <- {item.path.name} "
                f"(pages={page_count}, toc={len(toc)}, labels={labeled}, route={route}"
                f"{f', {note}' if note else ''})"
            )
        for item in mapped_webpages:
            is_rfc, target = canonicalize_rfc_url(item.url)
            kind = f"rfc-txt ({target})" if is_rfc else "docling-html"
            print(f"  URL  {item.bibkey} <- {item.url} ({kind})")
        return 0

    OUT_TEXT_DIR.mkdir(parents=True, exist_ok=True)
    docling_runner = DoclingRunner()
    manifest_rows: list[ManifestRow] = []

    for item in mapped_pdfs:
        print(f"Extracting PDF: {item.bibkey} ({item.path.name})...")
        row = extract_pdf(item, docling_runner, OUT_TEXT_DIR)
        manifest_rows.append(row)
        print(
            f"  -> {row.extractor}, pages={row.pages}, "
            f"low_text_pages={row.low_text_pages}, {row.notes}"
        )

    for item in mapped_webpages:
        print(f"Extracting URL: {item.bibkey} ({item.url})...")
        row = extract_webpage(item, docling_runner, OUT_TEXT_DIR)
        manifest_rows.append(row)
        print(f"  -> {row.extractor}, {row.notes}")

    write_manifest(manifest_rows, MANIFEST_PATH)
    print(f"Wrote manifest to {MANIFEST_PATH.relative_to(PROJECT_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
