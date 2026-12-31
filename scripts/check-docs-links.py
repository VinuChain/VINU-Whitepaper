#!/usr/bin/env python3
"""Validate local links and displayed URLs and addresses in the GitBook whitepaper."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
# <target with spaces>, or a bare target with one level of parentheses, then an
# optional quoted title. The last alternative catches targets it cannot read.
TARGET = (
    r"""\((?:\s*(?:<([^<>\n]+)>|((?:[^()\s<]|\([^()\s]*\))+))"""
    r"""(?:\s+(?:"[^"]*"|'[^']*'))?\s*\)|(?P<unreadable>[^)]+)\))"""
)
# Link text may contain an image.
MARKDOWN_LINK_RE = re.compile(
    r"(?<!!)\[(?P<label>(?:[^\[\]]|!\[[^\]]*\]\([^)]*\))+)\]" + TARGET
)
IMAGE_LINK_RE = re.compile(r"!\[[^\]]*\]" + TARGET)
GITBOOK_EMBED_RE = re.compile(r'{%\s*embed\s+url="([^"]+)"\s*%}')
HTML_SRC_RE = re.compile(r"""<(?:img|source)\b[^>]*\bsrc=(?:"([^"]+)"|'([^']+)')""")


def matches_label(label: str, target: str) -> bool:
    label = label.strip().strip("*_`")
    if label.lower().startswith(("https://", "http://")):
        return label == target
    if re.fullmatch(r"0x[0-9a-f]{40}", label, re.IGNORECASE):
        url = urlparse(target)
        return (
            url.scheme == "https"
            and bool(url.netloc)
            and url.path.rstrip("/").rsplit("/", 1)[-1].lower() == label.lower()
        )
    return True


def resolve_local_path(source: Path, target: str) -> Path:
    path_text = unquote(urlparse(target).path)
    if not path_text:
        return source

    candidate = (source.parent / path_text).resolve()
    if not candidate.is_relative_to(ROOT):
        raise ValueError(f"{target} resolves outside the repository")
    return candidate


def iter_markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.relative_to(ROOT).parts
    )


def check_links() -> list[str]:
    errors: list[str] = []
    markdown_files = iter_markdown_files()
    summary = ROOT / "SUMMARY.md"
    linked_docs = set()

    for source in markdown_files:
        text = source.read_text(encoding="utf-8")
        for pattern in (MARKDOWN_LINK_RE, IMAGE_LINK_RE, GITBOOK_EMBED_RE, HTML_SRC_RE):
            for match in pattern.finditer(text):
                target = match.group(match.lastindex).strip()
                if match.lastgroup == "unreadable":
                    errors.append(
                        f"{source.relative_to(ROOT)}: unreadable target {target}"
                    )
                    continue

                try:
                    if pattern is MARKDOWN_LINK_RE and not matches_label(match["label"], target):
                        errors.append(
                            f"{source.relative_to(ROOT)}: {match['label']} does not match {target}"
                        )
                    if target.startswith("#") or urlparse(target).scheme:
                        continue
                    resolved = resolve_local_path(source, target)
                except ValueError as exc:
                    errors.append(f"{source.relative_to(ROOT)}: {exc}")
                    continue

                if source == summary and pattern is MARKDOWN_LINK_RE:
                    linked_docs.add(resolved)
                if not resolved.exists():
                    errors.append(
                        f"{source.relative_to(ROOT)}: missing local target {target}"
                    )

    unlisted_docs = [
        path.relative_to(ROOT).as_posix()
        for path in markdown_files
        if path.name != "SUMMARY.md" and path.resolve() not in linked_docs
    ]
    if unlisted_docs:
        errors.append(
            "SUMMARY.md does not list: " + ", ".join(sorted(unlisted_docs))
        )

    return errors


def main() -> int:
    errors = check_links()
    if errors:
        print("Docs link check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Docs link check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
