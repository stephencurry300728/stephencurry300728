"""Render a small SVG card using GitHub's public profile API response."""
import json
import sys

with open(sys.argv[1], encoding="utf-8") as source:
    profile = json.load(source)

values = [int(profile[key]) for key in ("public_repos", "followers", "following")]
labels = ["PUBLIC REPOS", "FOLLOWERS", "FOLLOWING"]
colors = ["#7558e8", "#e767aa", "#20a9be"]
items = []
for index, (value, label, color) in enumerate(zip(values, labels, colors)):
    x = 140 + index * 240
    items.append(f'<text x="{x}" y="76" fill="{color}" font-size="38" font-weight="800" text-anchor="middle">{value}</text>')
    items.append(f'<text x="{x}" y="108" fill="#666b86" font-size="12" font-weight="700" letter-spacing="1.5" text-anchor="middle">{label}</text>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="144" viewBox="0 0 760 144" role="img" aria-label="GitHub public profile statistics">
<rect x="1" y="1" width="758" height="142" rx="20" fill="#f8f7ff" stroke="#e5e1f6"/>
<path d="M260 36v72M500 36v72" stroke="#e8e5f4"/>
<g font-family="Arial, sans-serif">{''.join(items)}</g>
</svg>'''
with open(sys.argv[2], "w", encoding="utf-8") as output:
    output.write(svg)
