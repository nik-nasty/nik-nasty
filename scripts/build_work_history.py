"""Redraws work_history.svg from nik-nasty's GitHub contribution record.

Runs nightly in GitHub Actions (.github/workflows/update-work-history.yml).
Needs STATS_TOKEN in the environment: a read-only token for nik-nasty.
Counts come from the same record as the green squares on the profile,
so private client work is included as numbers, never as repo names.

Local preview without a token:  python scripts/build_work_history.py --sample
"""
import datetime as dt
import json
import os
import sys
import urllib.request

LOGIN = "nik-nasty"
START = dt.date(2026, 10, 1)         # when I started working from my own account
OUT = "work_history.svg"
STATIC_TILE = ("200+", "HTML pages built")

FONT = 'font-family="Poppins, Segoe UI, Arial, sans-serif"'
INK, MUTED, BRAND = "#17121C", "#4F4559", "#6E52A3"
BAR, TILE, GRID = "#A98BD9", "#E3D7F5", "#E4DAF2"
HEAT = ["#F3EEFA", "#E0D3F4", "#C9B4EC", "#A98BD9", "#7E62B5"]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
WORDS = "Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve".split()


# ---------- 1. Fetch: one GraphQL call per year of history ----------
QUERY = """query($login:String!,$from:DateTime!,$to:DateTime!){
  user(login:$login){contributionsCollection(from:$from,to:$to){
    contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""


def fetch_days(token, today):
    days = {}
    start = START
    while start <= today:
        end = min(start.replace(year=start.year + 1) - dt.timedelta(days=1), today)
        body = json.dumps({"query": QUERY, "variables": {
            "login": LOGIN,
            "from": f"{start}T00:00:00Z",
            "to": f"{end}T23:59:59Z"}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql", data=body,
            headers={"Authorization": f"bearer {token}",
                     "Content-Type": "application/json"})
        data = json.load(urllib.request.urlopen(req))
        if "errors" in data:
            sys.exit(f"GitHub said: {data['errors']}")
        weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        for w in weeks:
            for d in w["contributionDays"]:
                day = dt.date.fromisoformat(d["date"])
                if START <= day <= today:
                    days[day] = d["contributionCount"]
        start = end + dt.timedelta(days=1)
    return days


def sample_days(today):
    import random
    random.seed(4)
    d, days = START, {}
    while d <= today:
        days[d] = random.choice([0, 0, 1, 2, 3, 5, 8, 12])
        d += dt.timedelta(days=1)
    return days


# ---------- 2. Summarise ----------
def summarise(days, today):
    months = []
    y, m = START.year, START.month
    while (y, m) <= (today.year, today.month):
        total = sum(c for d, c in days.items() if (d.year, d.month) == (y, m))
        months.append((MONTHS[m - 1], y, total))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return {
        "total": sum(days.values()),
        "active": sum(1 for c in days.values() if c),
        "months": months,
        "busiest": max(months, key=lambda x: x[2]),
    }


# ---------- 3. Draw ----------
def text(x, y, s, size, weight=700, fill=INK, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return (f'<text x="{x}" y="{y}"{a} {FONT} font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{s}</text>')


def nice_max(v):
    for step in (5, 10, 20, 40, 50, 80, 100, 200, 250, 500, 1000):
        if v <= step * 3:
            return step * 3, step
    return v, v // 3


def draw(s, days, today):
    n = len(s["months"])
    span = f"{MONTHS[START.month - 1].upper()} {START.year} TO {MONTHS[today.month - 1].upper()} {today.year}"
    months_word = WORDS[n] if n < len(WORDS) else str(n)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 760" width="900" height="760">',
           '<rect width="900" height="760" rx="16" fill="#fff"/><rect width="900" height="230" rx="16" fill="#F1EBFA"/><rect y="200" width="900" height="30" fill="#F1EBFA"/>',
           text(36, 52, f"GITHUB HISTORY · {span}", 12, 700, BRAND).replace("<text ", '<text letter-spacing="2.4" '),
           f'<text x="36" y="104" {FONT} font-size="46" font-weight="900" fill="{INK}">'
           f'{s["total"]:,} contributions. <tspan fill="{BRAND}">{months_word} months.</tspan></text>']

    bm = s["busiest"]
    tiles = [(f'{s["total"]:,}', "contributions"),
             (str(s["active"]), "active days"),
             (str(bm[2]), f"busiest month, {bm[0]} {bm[1]}"),
             STATIC_TILE]
    for i, (big, small) in enumerate(tiles):
        x = 36 + i * 210
        out.append(f'<rect x="{x}" y="128" width="196" height="78" rx="10" fill="{TILE}"/>')
        out.append(text(x + 16, 170, big, 32, 900))
        out.append(text(x + 16, 192, small, 12, 600, MUTED))

    # Bar chart, full width
    out.append(text(36, 272, "Contributions per month", 20, 800))
    top, base, left, right = 300, 500, 70, 864
    ymax, step = nice_max(max(c for _, _, c in s["months"]) or 1)
    for k in range(4):
        y = base - (base - top) * k / 3
        out.append(f'<line x1="{left}" x2="{right}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        out.append(text(left - 8, y + 4, step * k, 11, 600, MUTED, "end"))
    slot = (right - left) / n
    bw = min(56, slot * 0.6)
    for i, (mon, yr, c) in enumerate(s["months"]):
        cx = left + slot * (i + 0.5)
        h = (base - top) * c / ymax
        out.append(f'<rect x="{cx - bw / 2:.1f}" y="{base - h:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="4" fill="{BAR}"/>')
        ly = base - h + 22 if h > 30 else base - h - 8
        out.append(text(f"{cx:.1f}", f"{ly:.1f}", c, 15, 800, anchor="middle"))
        label = mon if mon != "Jan" else f"Jan {str(yr)[2:]}"
        out.append(text(f"{cx:.1f}", 522, label, 13, 700, anchor="middle"))

    # Heatmap of days, most recent 58 weeks
    out.append(text(36, 574, f'{s["active"]} active days', 20, 800))
    first = START - dt.timedelta(days=(START.weekday() + 1) % 7)   # back to Sunday
    weeks = (today - first).days // 7 + 1
    skip = max(0, weeks - 58)
    hi = max(days.values()) or 1
    last_month = None
    for w in range(skip, weeks):
        x = 36 + (w - skip) * 14
        for dow in range(7):
            d = first + dt.timedelta(days=w * 7 + dow)
            if d < START or d > today:
                continue
            c = days.get(d, 0)
            lvl = 0 if c == 0 else min(4, 1 + int(3 * c / hi))
            out.append(f'<rect x="{x}" y="{608 + dow * 14}" width="11" height="11" rx="2" fill="{HEAT[lvl]}"/>')
            if d.day == 1 and d.month != last_month:
                out.append(text(x, 600, MONTHS[d.month - 1], 11, 700, MUTED))
                last_month = d.month

    out.append(text(36, 740, f"Source: my GitHub contribution record, client work included as counts only. Updated {today:%d %b %Y}.", 11, 600, MUTED))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=2))).date()
    if "--sample" in sys.argv:
        days = sample_days(today)
    else:
        token = os.environ.get("STATS_TOKEN")
        if not token:
            sys.exit("STATS_TOKEN is missing")
        days = fetch_days(token, today)
    s = summarise(days, today)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(draw(s, days, today))
    print(f'{s["total"]} contributions, {s["active"]} active days, {len(s["months"])} months')


if __name__ == "__main__":
    main()
