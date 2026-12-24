---
name: seo-llms-txt-generator
version: 0.1.0
description: Audit static HTML pages for core on-page SEO tags and generate clean llms.txt and robots.txt rules for search engines and AI crawlers. Use when preparing a website or docs repo for search and AI discovery.
license: MIT
---

# Technical SEO & `llms.txt` Generator

## When to Use
- Auditing a static site, docs folder, or landing page before launch.
- Creating an `llms.txt` index so AI assistants and search crawlers can parse key pages cleanly.

## Workflow
1. Run `python scripts/check_seo_basics.py <path-to-html-dir>` to scan `.html` files for missing `<title>`, `<meta name="description">`, multiple `<h1>` tags, or missing `<link rel="canonical">`.
2. Fix any flagged HTML issues using concise titles (50–60 chars) and descriptions (120–155 chars).
3. Generate or update `llms.txt` at the site root with the project summary, primary documentation links, and clean Markdown descriptions.
