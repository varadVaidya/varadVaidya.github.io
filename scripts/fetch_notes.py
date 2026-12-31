#!/usr/bin/env python3
"""
Fetch allowlisted LaTeX PDF releases into static/notes/pdfs/ and generate
corresponding Hugo course-note landing pages in content/notes/courses/_generated/.

Also runs a lightweight safety lint on any non-draft Markdown paper notes under
notes-src/papers/.

Usage:
    python3 scripts/fetch_notes.py
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

BANNED_PATTERNS = [
    re.compile(r"\bDRDO\b", re.IGNORECASE),
    re.compile(r"\bCAIR\b"),
    re.compile(r"surveillance_drdo", re.IGNORECASE),
    re.compile(r"vaidyavarad2001@gmail\.com", re.IGNORECASE),
]


def parse_simple_yaml(text: str) -> list[dict]:
    """Minimal dependency-free parser for data/notes_sources.yaml."""
    items: list[dict] = []
    cur: dict | None = None
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].rstrip() if not raw.lstrip().startswith("#") else ""
        if not line.strip():
            continue
        if line.strip() == "sources:":
            continue
        if line.lstrip().startswith("- "):
            if cur:
                items.append(cur)
            cur = {}
            rest = line.lstrip()[2:]
            if ":" in rest:
                k, v = rest.split(":", 1)
                cur[k.strip()] = parse_scalar(v.strip())
        elif cur is not None and ":" in line:
            k, v = line.split(":", 1)
            cur[k.strip()] = parse_scalar(v.strip())
    if cur:
        items.append(cur)
    return items


def parse_scalar(v: str):
    if v.lower() == "true":
        return True
    if v.lower() == "false":
        return False
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        if not inner:
            return []
        return [p.strip().strip('"').strip("'") for p in inner.split(",")]
    if re.fullmatch(r"\d+", v):
        return int(v)
    return v.strip('"').strip("'")


def github_get_json(url: str) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "varadVaidya-site-fetch-notes",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download_file(url: str, dest: Path) -> None:
    headers = {"User-Agent": "varadVaidya-site-fetch-notes"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/octet-stream"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=45) as resp:
        dest.write_bytes(resp.read())


def write_course_page(out_dir: Path, entry: dict, published_at: str) -> None:
    slug = entry["slug"]
    title = entry["title"]
    desc = entry.get("description", "")
    pages = entry.get("pages", "")
    tags_json = json.dumps(entry.get("tags", []))
    attribution = entry.get("attribution", "")
    repo = entry["repo"]
    date = published_at[:10] if published_at else "2026-04-15"
    pages_line = f"pages: {pages}\n" if pages else ""
    md = (
        "---\n"
        f"title: {json.dumps(title)}\n"
        f"date: {date}\n"
        f"description: {json.dumps(desc)}\n"
        f"{pages_line}"
        f"tags: {tags_json}\n"
        f"attribution: {json.dumps(attribution)}\n"
        f"pdf_url: \"/notes/pdfs/{slug}.pdf\"\n"
        f"source_repo: \"https://github.com/{repo}\"\n"
        f"url: \"/notes/courses/{slug}/\"\n"
        "---\n\n"
        f"{desc}\n"
    )
    (out_dir / f"{slug}.md").write_text(md, encoding="utf-8")


def lint_paper_notes(papers_dir: Path) -> int:
    if not papers_dir.exists():
        return 0
    errors = 0
    for md_file in sorted(papers_dir.glob("*.md")):
        text = md_file.read_text(encoding="utf-8", errors="replace")
        # Only lint published (non-draft) notes
        fm_match = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
        if fm_match and re.search(r"^\s*draft\s*:\s*true\b", fm_match.group(1), re.MULTILINE):
            continue
        for pat in BANNED_PATTERNS:
            if pat.search(text):
                print(
                    f"ERROR: Safety lint matched /{pat.pattern}/ in published note {md_file}",
                    file=sys.stderr,
                )
                errors += 1
    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    manifest = repo_root / "data" / "notes_sources.yaml"
    pdf_dir = repo_root / "static" / "notes" / "pdfs"
    gen_dir = repo_root / "content" / "notes" / "courses" / "_generated"

    pdf_dir.mkdir(parents=True, exist_ok=True)
    gen_dir.mkdir(parents=True, exist_ok=True)

    # Lint any published paper notes from research-notes mount
    lint_errors = lint_paper_notes(repo_root / "notes-src" / "papers")
    if lint_errors:
        return 1

    if not manifest.exists():
        print("No data/notes_sources.yaml found; skipping.")
        return 0

    entries = parse_simple_yaml(manifest.read_text(encoding="utf-8"))
    for entry in entries:
        if entry.get("publish") is not True:
            print(f"Skipping non-published source: {entry.get('slug')}")
            continue

        slug = entry["slug"]
        repo = entry["repo"]
        asset_name = entry["asset"]
        dest_pdf = pdf_dir / f"{slug}.pdf"
        published_at = ""

        try:
            rel = github_get_json(f"https://api.github.com/repos/{repo}/releases/latest")
            published_at = rel.get("published_at", "")
            asset = next((a for a in rel.get("assets", []) if a.get("name") == asset_name), None)
            if not asset:
                raise RuntimeError(f"Asset {asset_name} not found in latest release of {repo}")
            download_file(asset["browser_download_url"], dest_pdf)
            print(f"Fetched {repo}/{asset_name} -> {dest_pdf} ({dest_pdf.stat().st_size} bytes)")
        except (urllib.error.URLError, RuntimeError, TimeoutError) as exc:
            if dest_pdf.exists():
                print(f"Warning: could not refresh {slug} ({exc}); keeping cached local PDF.")
            else:
                print(f"Warning: could not fetch {slug} ({exc}); skipping page generation.", file=sys.stderr)
                continue

        write_course_page(gen_dir, entry, published_at)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
