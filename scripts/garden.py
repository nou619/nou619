"""Grow the contribution garden from live GitHub data.

In GitHub Actions it uses the GraphQL API with the built-in token. Without a token it
reads the public contribution calendar, so it also runs on a laptop.
If the data cannot be fetched it stops and the last garden stays in place.
"""
import datetime as dt, json, os, re, urllib.request
from pathlib import Path
from pixel import *

USER = os.environ.get("PROFILE_USER", "nou619")
OUT = Path(__file__).resolve().parent.parent / "assets"


def get(url, data=None, token=None):
    head = {"User-Agent": "pixel-garden"}
    if token: head["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=data, headers=head)
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")


def fetch():
    """Returns ({date: count}, public repository count)."""
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        q = ("query($u:String!){user(login:$u){repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount}"
             "contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}")
        res = json.loads(get("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"u": USER}}).encode(), token))
        if res.get("errors"): raise SystemExit(f"GraphQL error: {res['errors']}")
        u = res["data"]["user"]
        days = {d["date"]: d["contributionCount"] for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]}
        return days, u["repositories"]["totalCount"]
    page = get(f"https://github.com/users/{USER}/contributions")
    ids = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", page):
        ids[re.search(r'id="([^"]+)"', tag)[1]] = re.search(r'data-date="([^"]+)"', tag)[1]
    days = {}
    for ref, tip in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)<', page):
        if ref in ids:
            n = re.match(r"\s*(\d+)", tip); days[ids[ref]] = int(n[1]) if n else 0
    if len(days) < 300: raise SystemExit("Could not read the contribution calendar")
    return days, json.loads(get(f"https://api.github.com/users/{USER}"))["public_repos"]


def plant(n, i):
    """One week. Taller and fuller means more contributions."""
    c = Canvas()
    if n == 0:
        c.rect(1, -1, 1, 1, "moss"); c.rect(3, -2, 1, 2, "leaf")
        return c.svg(2)
    h = min(26, 4 + round(n ** .7 * 3.2))
    c.rect(2, -h, 1, h, "moss")
    for k in range(3, h-2, 5): c.rect(0 if k % 2 else 3, -k, 2, 2, "leaf")
    petal = ("lilac", "pink", "mint", "violet")[i % 4]
    if n < 3: c.rect(1, -h-2, 3, 3, petal); c.dot(2, -h-3, "plum")
    else:
        c.rect(1, -h-3, 3, 5, petal); c.rect(0, -h-2, 5, 3, petal); c.rect(2, -h-1, 1, 1, "wood")
    return c.svg(2, "sway", f"animation-delay:-{i*.43 % 4:.2f}s;animation-duration:{3+i%3}s")


def draw(days, repos):
    dates = sorted(days); total = sum(days.values()); active = sum(v > 0 for v in days.values())
    nice = lambda d: f"{int(d[8:])} {dt.date.fromisoformat(d):%b}"
    weeks, start = [], dt.date.fromisoformat(dates[0])
    for d in dates:
        k = (dt.date.fromisoformat(d) - start).days // 7
        while len(weeks) <= k: weeks.append([d, 0])
        weeks[k][1] += days[d]
    weeks = weeks[-53:]
    desc = f"{total} contributions in the last year on {active} active days; {repos} public repositories. Updated {nice(dates[-1])} {dates[-1][:4]}. Each plant is one week."
    s = ""
    for i, (a, b) in enumerate(((str(total), "contributions"), (str(active), "active days"), (str(repos), "public repos"))):
        s += text(a, 28+i*170, 66, 36, "plum", 700) + text(b, 28+i*170, 92, 16)
    s += text(f"updated {nice(dates[-1])}", 612, 60, 15, "plum", 400, "end")
    s += f'<path d="M24 190H616" stroke="{P["leaf"]}" stroke-width="3" stroke-linecap="round"/>'
    last = None
    for i, (d, n) in enumerate(weeks):
        x = 28 + i*11; s += f'<g transform="translate({x} 189)">{plant(n, i)}</g>'
        mon = dt.date.fromisoformat(d)
        if mon.month != last and i < 51 and (last or mon.day < 15): s += text(f"{mon:%b}", x, 214, 14, "plum")
        last = mon.month
    (OUT / "garden.svg").write_text(document(640, 236, "Live contribution garden", desc, s), encoding="utf-8", newline="\n")
    print(desc)


if __name__ == "__main__":
    draw(*fetch())
