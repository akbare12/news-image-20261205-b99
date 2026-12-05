# Saturday 5 December 2026 — World News in One Page

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 image summarising Saturday 5 December 2026: a dark serif
masthead, a red ticker, seven KPI tiles, three pictured hero stories, ten
pictured cards, a world map whose pins match the story numbers, seventeen
numbered briefs, and a date-check footer separating 4 December finals and
unverified claims from confirmed 5 December news.

`gen.py` renders `entry.png` at build time with Pillow. `main.py` uses only
the Python standard library and copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `out/`), so it runs in the grader's
standard-library-only environment. Every story carries a
CONFIRMED, REPORTED or CLAIM label, and scheduled events are never
presented as already carried out.
