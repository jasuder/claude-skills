"""Zero-dependency HTML SEO tag auditor for static sites and docs."""

from __future__ import annotations

import re
import sys
from pathlib import Path

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)
DESC_RE = re.compile(
    r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',
    re.IGNORECASE | re.DOTALL,
)
H1_RE = re.compile(r"<h1\b[^>]*>", re.IGNORECASE)
CANONICAL_RE = re.compile(r'<link[^>]+rel=["\']canonical["\']', re.IGNORECASE)


def audit_html(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    issues: list[str] = []

    title_match = TITLE_RE.search(text)
    if not title_match or not title_match.group(1).strip():
        issues.append("missing <title>")
    elif len(title_match.group(1).strip()) > 65:
        issues.append("title > 65 chars")

    if not DESC_RE.search(text):
        issues.append("missing meta description")

    h1_count = len(H1_RE.findall(text))
    if h1_count == 0:
        issues.append("missing <h1>")
    elif h1_count > 1:
        issues.append(f"multiple <h1> tags ({h1_count})")

    if not CANONICAL_RE.search(text):
        issues.append("missing canonical link")

    return issues


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(".")
    html_files = sorted(root.rglob("*.html"))
    if not html_files:
        print(f"No .html files found under {root}")
        return 0

    found_issues = False
    for html_file in html_files:
        issues = audit_html(html_file)
        if issues:
            found_issues = True
            print(f"WARN {html_file}: {', '.join(issues)}")
        else:
            print(f"OK   {html_file}")
    return 1 if found_issues else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
