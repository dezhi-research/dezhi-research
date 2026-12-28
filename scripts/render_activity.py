#!/usr/bin/env python3
"""Build an animated light SVG from the account's GitHub contribution calendar.

Uses the workflow's repository-scoped GITHUB_TOKEN, not a personal access token.
No private repository names, commit messages, or individual event details are saved.
"""
from __future__ import annotations
import datetime as dt
import json
import math
import os
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT = REPO_ROOT / "assets" / "activity-light.svg"
QUERY = """
query($login:String!, $from:DateTime!, $to:DateTime!) {
  user(login:$login) {
    contributionsCollection(from:$from, to:$to) {
      contributionCalendar {
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""
COLORS = {
    "NONE": "#EDF3F7", "FIRST_QUARTILE": "#CBEDE8",
    "SECOND_QUARTILE": "#95DBCF", "THIRD_QUARTILE": "#50BAAB",
    "FOURTH_QUARTILE": "#078C86"
}

def fetch_calendar(login, today):
    first = today - dt.timedelta(days=364)
    variables = {"login": login, "from": first.isoformat() + "T00:00:00Z",
                 "to": today.isoformat() + "T23:59:59Z"}
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                 "Content-Type": "application/json",
                 "User-Agent": "dezhi-research-profile-calendar"},
        method="POST")
    with urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("errors"):
        raise RuntimeError("Calendar request failed: " + str(data["errors"]))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = {dt.date.fromisoformat(day["date"]): (int(day["contributionCount"]), day["contributionLevel"])
            for week in weeks for day in week["contributionDays"]}
    expected = [first + dt.timedelta(days=i) for i in range(365)]
    if any(day not in days for day in expected):
        raise RuntimeError("Calendar coverage is incomplete; retaining previous asset")
    return {day: days[day] for day in expected}

def render(days, login):
    first, last = min(days), max(days)
    if (last - first).days != 364 or len(days) != 365:
        raise ValueError("Expected 365 consecutive calendar days")
    total = sum(count for count, _ in days.values())
    active = sum(count > 0 for count, _ in days.values())
    longest = streak = 0
    for day in sorted(days):
        streak = streak + 1 if days[day][0] > 0 else 0
        longest = max(longest, streak)
    sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    squares = []
    rows = {row: [] for row in range(7)}
    for day, (count, level) in sorted(days.items()):
        offset = (day - sunday).days
        x, y = 36 + offset // 7 * 19, 118 + offset % 7 * 17
        rows[offset % 7].append((x + 7.5, y + 6.5))
        color = COLORS.get(level)
        if color is None or count < 0:
            raise ValueError("Invalid contribution value")
        squares.append(f'<rect x="{x}" y="{y}" width="15" height="13" rx="2.5" fill="{color}"><title>{day}: {count} contributions</title></rect>')
    # Sweep each weekday row in alternate directions: an original snake-like traversal.
    trail = [point for row, points in rows.items()
             for point in sorted(points, reverse=bool(row % 2))]
    path = "M " + " L ".join(f"{x:g} {y:g}" for x, y in trail)
    x0, y0 = trail[0]
    relative_path = "M " + " L ".join(f"{x-x0:g} {y-y0:g}" for x, y in trail)
    length = sum(math.hypot(x2-x1, y2-y1) for (x1,y1),(x2,y2) in zip(trail, trail[1:]))
    tail, inner = length * 0.025, length * 0.013
    summary = f"{total:,} contributions, {active} active days, longest streak {longest} days"
    span = f"{first:%Y-%m-%d} — {last:%Y-%m-%d} (UTC)"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="294" viewBox="0 0 1100 294" role="img" aria-labelledby="title desc">
<title id="title">Public GitHub activity — {escape(login)}</title>
<desc id="desc">{escape(summary)}; {escape(span)}. An animated teal and violet snake traverses real calendar cells without changing the underlying counts.</desc>
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#F7FCFF"/><stop offset="1" stop-color="#F3FAF8"/></linearGradient>
<style>@media(prefers-reduced-motion:reduce){{.snake{{display:none}}}}</style></defs>
<rect x=".5" y=".5" width="1099" height="293" rx="16" fill="url(#bg)" stroke="#CEE0E9"/>
<g font-family="Arial, Helvetica, sans-serif" fill="#193352">
<text x="34" y="37" font-size="17" font-weight="700">Research activity</text>
<text x="1065" y="37" text-anchor="end" font-size="12" fill="#567089">{span}</text>
<text x="34" y="79" font-size="30" font-weight="700" fill="#078C86">{total:,}</text><text x="34" y="99" font-size="12" fill="#567089">contributions</text>
<text x="295" y="79" font-size="30" font-weight="700" fill="#3478C8">{active}</text><text x="295" y="99" font-size="12" fill="#567089">active days</text>
<text x="555" y="79" font-size="30" font-weight="700" fill="#7E66C5">{longest}</text><text x="555" y="99" font-size="12" fill="#567089">longest streak · days</text>
</g>
{''.join(squares)}
<g class="snake">
  <path d="{path}" fill="none" stroke="#7E66C5" stroke-opacity=".85" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{tail:.4f} {length+1:.4f}" stroke-dashoffset="{tail:.4f}">
    <animate attributeName="stroke-dashoffset" values="{tail:.4f};{tail-length:.4f}" dur="36s" repeatCount="indefinite"/>
  </path>
  <path d="{path}" fill="none" stroke="#42B6AE" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{inner:.4f} {length+1:.4f}" stroke-dashoffset="{inner:.4f}">
    <animate attributeName="stroke-dashoffset" values="{inner:.4f};{inner-length:.4f}" dur="36s" repeatCount="indefinite"/>
  </path>
  <circle cx="{x0:g}" cy="{y0:g}" r="6" fill="#FFFFFF" stroke="#078C86" stroke-width="2.5">
    <animateMotion path="{relative_path}" dur="36s" repeatCount="indefinite"/>
  </circle>
</g>
<g font-family="Arial, Helvetica, sans-serif" font-size="12" fill="#567089">
<text x="34" y="266">Visible contribution-calendar data · refreshed daily</text>
<text x="858" y="266">Less</text>
{''.join(f'<rect x="{890+i*21}" y="254" width="15" height="13" rx="2.5" fill="{color}"/>' for i,color in enumerate(COLORS.values()))}
<text x="1015" y="266">More</text></g></svg>'''

def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    login = os.environ.get("PROFILE_LOGIN", "dezhi-research")
    days = fetch_calendar(login, today)
    rendered = render(days, login)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(rendered, encoding="utf-8")

if __name__ == "__main__":
    main()
