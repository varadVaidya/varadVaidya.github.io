#!/usr/bin/env python3
"""
Generate content/publications.md from data/papers.bib.

Usage:
    python3 scripts/generate_publications.py
    python3 scripts/generate_publications.py --check
"""

import argparse
import html
import re
import sys
from collections import defaultdict
from pathlib import Path

YOUR_NAME = "Vaidya, Varad"
YOUR_NAME_DISPLAY = "Varad Vaidya"

SKIP_RAW_FIELDS = {"abbr", "code", "video", "arxiv", "pdf", "project", "note"}


def strip_comments(text: str) -> str:
    """Remove BibTeX comment lines starting with %."""
    lines = []
    for line in text.splitlines():
        if line.lstrip().startswith("%"):
            continue
        lines.append(line)
    return "\n".join(lines)


def parse_bibtex_value(s: str, pos: int) -> tuple[str, int]:
    """Parse a braced {...}, quoted \"...\", or bare BibTeX value."""
    n = len(s)
    while pos < n and s[pos].isspace():
        pos += 1
    if pos >= n:
        return "", pos

    if s[pos] == "{":
        depth = 1
        pos += 1
        start = pos
        while pos < n and depth > 0:
            if s[pos] == "{" and (pos == 0 or s[pos - 1] != "\\"):
                depth += 1
            elif s[pos] == "}" and (pos == 0 or s[pos - 1] != "\\"):
                depth -= 1
            pos += 1
        return s[start : pos - 1], pos

    if s[pos] == '"':
        pos += 1
        start = pos
        while pos < n:
            if s[pos] == '"' and s[pos - 1] != "\\":
                break
            pos += 1
        return s[start:pos], pos + 1

    start = pos
    while pos < n and s[pos] not in ",}":
        pos += 1
    return s[start:pos].strip(), pos


def parse_bibtex(bib_content: str) -> list[dict]:
    """Balanced-brace BibTeX parser skipping %-commented entries."""
    s = strip_comments(bib_content)
    entries = []
    pos = 0
    n = len(s)

    while pos < n:
        at = s.find("@", pos)
        if at == -1:
            break
        m = re.match(r"@(\w+)\s*\{", s[at:])
        if not m:
            pos = at + 1
            continue

        entry_type = m.group(1).lower()
        cur = at + m.end()
        comma = s.find(",", cur)
        if comma == -1:
            break
        entry_key = s[cur:comma].strip()
        cur = comma + 1

        fields: dict = {"type": entry_type, "key": entry_key}
        raw_fields: list[tuple[str, str]] = []

        while cur < n:
            while cur < n and s[cur] in " \t\r\n,":
                cur += 1
            if cur >= n or s[cur] == "}":
                cur += 1
                break
            fm = re.match(r"([A-Za-z0-9_-]+)\s*=", s[cur:])
            if not fm:
                cur += 1
                continue
            field_name = fm.group(1).lower()
            cur += fm.end()
            val, cur = parse_bibtex_value(s, cur)
            clean_val = " ".join(val.split())
            fields[field_name] = clean_val
            if field_name not in SKIP_RAW_FIELDS and clean_val:
                raw_fields.append((field_name, clean_val))

        if entry_type in {"comment", "string", "preamble"}:
            pos = cur
            continue

        # Build clean academic BibTeX block for copy button
        bib_lines = [f"@{entry_type}{{{entry_key},"]
        for k, v in raw_fields:
            bib_lines.append(f"  {k:<9} = {{{v}}},")
        bib_lines.append("}")
        fields["_raw_bibtex"] = "\n".join(bib_lines)

        entries.append(fields)
        pos = cur

    return entries


def format_authors(author_str: str) -> str:
    """Format author list, HTML-escaping names and bolding YOUR_NAME."""
    authors = [a.strip() for a in author_str.split(" and ") if a.strip()]
    formatted = []
    for author in authors:
        if author.lower() == "others":
            formatted.append("et al.")
            continue
        if "," in author:
            parts = [p.strip() for p in author.split(",", 1)]
            display_name = f"{parts[1]} {parts[0]}".strip()
        else:
            display_name = author
        safe = html.escape(display_name)
        if (
            YOUR_NAME.lower() in author.lower()
            or YOUR_NAME_DISPLAY.lower() in display_name.lower()
        ):
            formatted.append(f"<strong>{safe}</strong>")
        else:
            formatted.append(safe)
    return ", ".join(formatted)


def month_sort_key(entry: dict) -> int:
    months = {
        "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
        "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
    }
    m = entry.get("month", "").strip().lower()[:3]
    if m in months:
        return months[m]
    try:
        return int(m)
    except ValueError:
        return 0


def format_entry_html(entry: dict) -> str:
    title = html.escape(entry.get("title", "Untitled").strip("{}"))
    authors = format_authors(entry.get("author", ""))
    year = html.escape(entry.get("year", ""))
    venue = html.escape(entry.get("journal") or entry.get("booktitle") or "")
    abbr = html.escape(entry.get("abbr", ""))
    key_id = re.sub(r"[^a-zA-Z0-9_-]", "-", entry["key"])

    lines = ['<div class="pub-card">']
    lines.append('  <div class="pub-header">')
    lines.append(f'    <div class="pub-title">{title}</div>')
    if abbr:
        lines.append(f'    <span class="venue-badge">{abbr}</span>')
    lines.append("  </div>")
    lines.append(f'  <div class="pub-authors">{authors}</div>')
    if venue:
        lines.append(f'  <div class="pub-venue">{venue}, {year}</div>')
    if entry.get("note"):
        lines.append(f'  <div class="pub-note">{html.escape(entry["note"])}</div>')

    links = []
    ext = 'target="_blank" rel="noopener noreferrer"'
    if entry.get("project"):
        links.append(f'<a href="{html.escape(entry["project"], quote=True)}">Project Page</a>')
    if entry.get("doi"):
        doi = html.escape(entry["doi"], quote=True)
        links.append(f'<a href="https://doi.org/{doi}" {ext}>DOI</a>')
    if entry.get("arxiv"):
        ax = html.escape(entry["arxiv"], quote=True)
        links.append(f'<a href="https://arxiv.org/abs/{ax}" {ext}>arXiv</a>')
    if entry.get("url"):
        links.append(f'<a href="{html.escape(entry["url"], quote=True)}" {ext}>Paper</a>')
    if entry.get("pdf"):
        links.append(f'<a href="{html.escape(entry["pdf"], quote=True)}" {ext}>PDF</a>')
    if entry.get("code"):
        links.append(f'<a href="{html.escape(entry["code"], quote=True)}" {ext}>Code</a>')
    if entry.get("video"):
        links.append(f'<a href="{html.escape(entry["video"], quote=True)}" {ext}>Video</a>')

    if links:
        lines.append(f'  <div class="pub-links">{" ".join(links)}</div>')

    raw_bib = html.escape(entry["_raw_bibtex"])
    lines.append('  <details class="bibtex-details">')
    lines.append("    <summary>BibTeX</summary>")
    lines.append('    <div class="bibtex-box">')
    lines.append(f'      <button type="button" class="copy-btn" data-copy-target="bib-{key_id}">Copy</button>')
    lines.append(f'      <pre id="bib-{key_id}"><code>{raw_bib}</code></pre>')
    lines.append("    </div>")
    lines.append("  </details>")
    lines.append("</div>")
    return "\n".join(lines)


def generate_publications_md(entries: list[dict]) -> str:
    by_year: dict[str, list[dict]] = defaultdict(list)
    for entry in entries:
        by_year[entry.get("year", "Unknown")].append(entry)

    sorted_years = sorted(by_year.keys(), reverse=True)
    lines = [
        "---",
        'title: "Publications"',
        'description: "Selected peer-reviewed publications and academic preprints"',
        "---",
        "",
        "<!-- This file is auto-generated from data/papers.bib -->",
        "<!-- Run: python3 scripts/generate_publications.py -->",
        "",
        '<div class="publications-page">',
        "",
        '<p class="muted" style="margin-top:0;">For the complete publication record, see <a href="https://scholar.google.com/citations?user=qc6CJjYAAAAJ" target="_blank" rel="noopener noreferrer">Google Scholar</a>.</p>',
        "",
    ]

    for year in sorted_years:
        lines.append(f'<div class="pub-year">{html.escape(year)}</div>')
        lines.append("")
        year_entries = sorted(by_year[year], key=month_sort_key, reverse=True)
        for entry in year_entries:
            lines.append(format_entry_html(entry))
            lines.append("")

    lines.append("</div>")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if publications.md is out of date")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    bib_path = repo_root / "data" / "papers.bib"
    output_path = repo_root / "content" / "publications.md"

    if not bib_path.exists():
        print(f"Error: {bib_path} not found", file=sys.stderr)
        return 1

    entries = parse_bibtex(bib_path.read_text(encoding="utf-8"))
    generated = generate_publications_md(entries)

    if args.check:
        current = output_path.read_text(encoding="utf-8") if output_path.exists() else ""
        if current != generated:
            print(
                "Error: content/publications.md is out of sync with data/papers.bib. "
                "Run: python3 scripts/generate_publications.py",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {output_path} is synced ({len(entries)} publication(s)).")
        return 0

    output_path.write_text(generated, encoding="utf-8")
    print(f"Generated {output_path} ({len(entries)} publication(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
