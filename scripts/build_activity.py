"""Draws the Activity section from your real GitHub data.

The GitHub Action runs this every day with its own token:
    GITHUB_TOKEN=... python3 scripts/build_activity.py nandit27
For a local look without a token:
    python3 scripts/build_activity.py --sample
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request
from collections import Counter

from design import THEMES, WIDTH, hline, section_head, svg, text, vline, write

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100) {
      nodes { languages(first: 10) { edges { size node { name } } } }
    }
  }
}
"""
LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(f"GitHub API error: {data['errors']}")
    user = data["data"]["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [[(d["date"], d["contributionCount"], LEVEL[d["contributionLevel"]])
              for d in w["contributionDays"]] for w in cal["weeks"]]
    langs = Counter()
    for repo in user["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] += e["size"]
    return cal["totalContributions"], weeks, langs.most_common(1)[0][0] if langs else "—"


def sample():
    rnd = random.Random(7)
    start = dt.date.today() - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)
    weeks, day = [], start
    while day <= dt.date.today():
        week = []
        for _ in range(7):
            if day > dt.date.today():
                break
            n = max(0, int(rnd.gauss(3, 4)))
            week.append((day.isoformat(), n, min(4, (n + 2) // 3)))
            day += dt.timedelta(days=1)
        weeks.append(week)
    total = sum(n for w in weeks for _, n, _ in w)
    return total, weeks, "Python"


def streak(weeks):
    days = [n for w in weeks for _, n, _ in w]
    if days and days[-1] == 0:      # today not counted until you push
        days = days[:-1]
    count = 0
    for n in reversed(days):
        if n == 0:
            break
        count += 1
    return count


def mix(hex_color, alpha, base):
    a = [int(hex_color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * alpha + y * (1 - alpha)):02X}" for x, y in zip(a, b))


def draw(t, total, weeks, lang):
    base = "#FFFFFF" if t is THEMES["light"] else "#0D1117"
    levels = [t["heat0"]] + [mix(t["accent"], a, base) for a in (0.3, 0.55, 0.8, 1.0)]
    b = section_head("04", "Activity", t, right="Redrawn daily by a GitHub Action")
    b += hline(44, t["fg"])
    s = streak(weeks)
    stats = [(f"{total:,}", "Contributions, last year"),
             (f"{s} day" + ("" if s == 1 else "s"), "Current streak"),
             (lang, "Most-used language")]
    col = WIDTH / 3
    for i, (value, label) in enumerate(stats):
        x = round(i * col + (20 if i else 0), 1)
        if i:
            b += vline(round(i * col, 1), 45, 136, t["rule"])
        b += text(x, 92, value, 32, t["fg"], "sans", 400, spacing=-0.6)
        b += text(x, 118, label, 12, t["muted"], "mono", spacing=0.8, upper=True)
    b += hline(136, t["rule"])
    top, cell, step = 164, 11, 14
    for wi, week in enumerate(weeks):
        for date, n, lvl in week:
            wd = (dt.date.fromisoformat(date).weekday() + 1) % 7
            b += (f'<rect x="{wi * step}" y="{top + wd * step}" width="{cell}" height="{cell}" '
                  f'fill="{levels[lvl]}"><title>{date}: {n}</title></rect>')
    ly = top + 7 * step + 22
    b += text(0, ly, "Less", 12, t["muted"], "mono")
    for i, c in enumerate(levels):
        b += f'<rect x="{40 + i * 15}" y="{ly - 10}" width="{cell}" height="{cell}" fill="{c}"/>'
    b += text(40 + 5 * 15 + 6, ly, "More", 12, t["muted"], "mono")
    return svg(ly + 8, b, f"{total} contributions in the last year, {s}-day streak, mostly {lang}")


if __name__ == "__main__":
    if "--sample" in sys.argv:
        data = sample()
    else:
        login = next((a for a in sys.argv[1:] if not a.startswith("-")), None)
        token = os.environ.get("GITHUB_TOKEN")
        if not login or not token:
            sys.exit("usage: GITHUB_TOKEN=... build_activity.py <login>   (or --sample)")
        data = fetch(login, token)
    for theme, t in THEMES.items():
        write("activity", theme, draw(t, *data))
    print("activity written to assets/")
