"""Render a rolling snapshot using the viewer's public contribution calendar."""
import json
import subprocess
from pathlib import Path

query = """{user(login:"thanvish21"){contributionsCollection{
contributionCalendar{weeks{contributionDays{date contributionCount}}}
}}}"""
data = json.loads(subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + query]))
weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"][-26:]
days = [day for week in weeks for day in week["contributionDays"]]
counts = [day["contributionCount"] for day in days]
title = f'{sum(counts)} contributions · {sum(n > 0 for n in counts)} active days'
svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 226">
<title>{title}</title><rect width="900" height="226" rx="18" fill="#0D1117"/>
<g font-family="sans-serif" fill="#f0f6fc">
<text x="32" y="63" font-size="36" font-weight="bold">{sum(counts)}</text>
<text x="32" y="93" font-size="19">contributions</text>
<text x="32" y="135" fill="#58A6FF" font-size="21">{sum(n > 0 for n in counts)} active days</text>
<text x="32" y="185" font-size="16">{days[0]['date']} – {days[-1]['date']}</text></g>''']
for col, week in enumerate(weeks):
    for row, day in enumerate(week["contributionDays"]):
        n = day["contributionCount"]
        color = ["#202936", "#244c77", "#367cc5", "#58A6FF", "#A78BFA"][sum(n >= t for t in (1, 3, 6, 10))]
        svg.append(f'<rect x="{275+23*col}" y="{35+23*row}" width="18" height="18" rx="4" fill="{color}"><title>{day["date"]} · {n}</title></rect>')
Path("assets/activity.svg").write_text("\n".join(svg + ["</svg>"]) + "\n")
