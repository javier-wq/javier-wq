"""Render a profile card from public repositories returned by gh api."""

import json
import sys
from pathlib import Path

repositories = [
    repo for page in json.load(sys.stdin) for repo in page
    if not repo["fork"] and not repo["private"]
]
metrics = [
    ("Public repositories", len(repositories)),
    ("Stars received", sum(repo["stargazers_count"] for repo in repositories)),
    ("Forks received", sum(repo["forks_count"] for repo in repositories)),
]
columns = []
for index, (label, value) in enumerate(metrics):
    x = 36 + index * 350
    columns.append(
        f'  <text x="{x}" y="71" fill="#65f7dc" font-size="42">{value:,}</text>\n'
        f'  <text x="{x}" y="110" fill="#f2eafe" font-size="26">{label}</text>'
    )
title = ", ".join(f"{label}: {value:,}" for label, value in metrics)
content = "\n".join(columns)
Path("assets/github-stats.svg").write_text(
    f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="146" viewBox="0 0 1080 146">
<title>{title}</title>
<rect width="1080" height="146" rx="14" fill="#161433"/>
<path d="M358 33v80m350-80v80" stroke="#605289"/>
<g font-family="system-ui, sans-serif" font-weight="600">
{content}
</g>
</svg>
''',
    encoding="utf-8",
)
