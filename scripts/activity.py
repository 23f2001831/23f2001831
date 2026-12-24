"""Draw the last 12 months on GitHub as a joint plot.

Each dot is a day, sized by contributions. Bars on top add up each week,
bars on the right add up each weekday. A GitHub Action runs this daily.
"""
import json
import os
import urllib.request
from datetime import date

from draw import THEMES, save, text

USER = "23f2001831"
QUERY = """query($user: String!) { user(login: $user) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }"""


def fetch_days():
    """Return {date: contributions} for the last year from the GitHub API."""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"user": USER}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"})
    reply = json.load(urllib.request.urlopen(request, timeout=30))
    weeks = reply["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {date.fromisoformat(d["date"]): d["contributionCount"]
            for week in weeks for d in week["contributionDays"]}


def draw(days, noun="contributions"):
    first = min(days)
    offset = (first.weekday() + 1) % 7                       # rows start on Sunday, like GitHub
    cell = lambda day: divmod((day - first).days + offset, 7)  # -> (week, weekday)

    weeks = cell(max(days))[0] + 1
    per_week, per_weekday = [0] * weeks, [0] * 7
    for day, count in days.items():
        week, weekday = cell(day)
        per_week[week] += count
        per_weekday[weekday] += count

    total, active = sum(days.values()), sum(c > 0 for c in days.values())
    busiest = max(days, key=days.get)
    peak = max(days[busiest], 1)

    width, height, left, top, step = 880, 292, 48, 126, 14
    right, bottom = left + weeks * step, top + 7 * step
    style = ("@keyframes show{from{opacity:0}}"
             ".w{animation:show .5s ease-out backwards}")

    for theme, t in THEMES.items():
        parts = []

        # Summary sentence
        parts.append(text(f"{total:,} {noun} on {active} days.", "inter-bold", 19, 0, 20, t["text"]))
        parts.append(text(f"Busiest day: {busiest.day} {busiest:%B}, with {days[busiest]}.",
                          "inter", 16, 0, 46, t["muted"]))

        # One group per week: its bar on top, then its seven days
        columns = [[] for _ in range(weeks)]
        for week, count in enumerate(per_week):
            if count:
                bar = max(2, 48 * count / max(per_week))
                columns[week].append(f'<rect x="{left + week * step + 2}" y="{top - 10 - bar:.1f}" '
                                     f'width="{step - 4}" height="{bar:.1f}" fill="{t["accent"]}"/>')
        for day, count in days.items():
            week, weekday = cell(day)
            radius = 2.6 + 4.2 * (count / peak) ** 0.5 if count else 1.4
            columns[week].append(
                f'<circle cx="{left + (week + .5) * step:.0f}" cy="{top + (weekday + .5) * step:.0f}" '
                f'r="{radius:.1f}" fill="{t["green"] if count else t["line"]}"/>')
        for week, shapes in enumerate(columns):
            parts.append(f'<g class="w" style="animation-delay:{week * .03:.2f}s">{"".join(shapes)}</g>')

        # Weekday names and totals
        for weekday, name in enumerate(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]):
            y = top + (weekday + .5) * step
            parts.append(text(name, "inter", 12, 0, y + 4, t["muted"]))
            bar = 64 * per_weekday[weekday] / max(max(per_weekday), 1)
            parts.append(f'<rect x="{right + 10}" y="{y - 4:.0f}" width="{bar:.1f}" height="8" fill="{t["accent"]}"/>')

        # Month names, at the first full week of each month
        for day in days:
            if day.day == 1 and cell(day)[0] < weeks - 1:
                parts.append(text(f"{day:%b}", "inter", 13, left + cell(day)[0] * step, bottom + 22, t["muted"]))

        parts.append(text("Each dot is a day; bigger means more. Bars add up each week and each weekday.",
                          "inter", 13, 0, height - 6, t["muted"]))
        save("activity", theme, width, height, parts, style)


if __name__ == "__main__":
    draw(fetch_days())
