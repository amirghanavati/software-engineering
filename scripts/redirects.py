from html import escape
from pathlib import Path

site = Path("site")
base = "https://amirghanavati.github.io/software-engineering/"
prefix = "en/software-engineering/"
lessons = ['git-github.md', 'golang.md', 'data-structures.md', 'software-architecture.md', 'data-consistency.md', 'concurrency-performance.md', 'api-design.md', 'sql-relational-modeling.md', 'devops.md', 'api-security.md']

for name in lessons + ["index.md"]:
    slug = name.removesuffix(".md") + "/"
    destination = base + (slug if name != "index.md" else "")
    old = site / prefix / (slug if name != "index.md" else "")
    old.mkdir(parents=True, exist_ok=True)
    target = escape(destination, quote=True)
    (old / "index.html").write_text(f'<!doctype html><meta charset="utf-8"><link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}"><a href="{target}">Open documentation</a><script>location.replace("{target}" + location.search + location.hash)</script>')

# Preserve the former Persian paths.
for name in lessons + ["index.md"]:
    slug = name.removesuffix(".md") + "/"
    destination = base + "fa/" + (slug if name != "index.md" else "")
    old = site / "fa/software-engineering" / (slug if name != "index.md" else "")
    old.mkdir(parents=True, exist_ok=True)
    target = escape(destination, quote=True)
    (old / "index.html").write_text(f'<!doctype html><meta charset="utf-8"><link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}"><a href="{target}">Open documentation</a><script>location.replace("{target}" + location.search + location.hash)</script>')
