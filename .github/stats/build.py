"""Baut die Stats Karte (Desktop und Handy) als animiertes SVG. Laeuft in GitHub Actions."""
import base64, json, os, pathlib, sys, urllib.request

USER = "KecksKruemmel"
HERE = pathlib.Path(__file__).resolve().parent
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def pages(url):
    page, sep = 1, "&" if "?" in url else "?"
    while True:
        items = api(f"{url}{sep}per_page=100&page={page}")
        yield from items
        if len(items) < 100:
            return
        page += 1


def collect():
    repos = [r for r in pages(f"https://api.github.com/users/{USER}/repos?type=owner") if not r["fork"] and not r["private"]]
    stars = sum(r["stargazers_count"] for r in repos)
    downloads = sum(
        a["download_count"]
        for r in repos
        for rel in pages(f"https://api.github.com/repos/{USER}/{r['name']}/releases")
        for a in rel["assets"]
    )
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}'
    res = api("https://api.github.com/graphql", {"query": q, "variables": {"u": USER}})
    contrib = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    return [("Downloads", downloads), ("Sterne", stars), ("Beiträge", contrib), ("Projekte", len(repos))]


CHROME = "#fff8e6 0,#ffd98a .16,#f59a10 .40,#5a2205 .50,#1a0d08 .54,#c4511a .60,#ffb84a .78,#fff4d6 .92,#aab4cf 1"


def gradient(ident, stops):
    body = "".join('<stop offset="{1}" stop-color="{0}"/>'.format(*s.split()) for s in stops.split(","))
    return f'<linearGradient id="{ident}" x1="0" y1=".12" x2=".12" y2=".86">{body}</linearGradient>'


def svg(stats, cols):
    font = base64.b64encode((HERE / "font.ttf").read_bytes()).decode()
    tw, th = (300, 220) if cols == 4 else (300, 200)
    rows = (len(stats) + cols - 1) // cols
    W, H = tw * cols, th * rows
    css = [
        f"@font-face{{font-family:KU;src:url(data:font/ttf;base64,{font}) format('truetype')}}",
        "text{font-family:KU,sans-serif;font-weight:900;text-anchor:middle}",
        "@keyframes sw{0%{transform:translateX(-60%)}60%,100%{transform:translateX(160%)}}",
        f".sw{{animation:sw 6s ease-in-out infinite}}",
    ]
    out = [
        "<defs>", gradient("ch", CHROME),
        '<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff4d6"/><stop offset=".25" stop-color="#f59a10"/><stop offset=".5" stop-color="#3a1a08"/><stop offset=".75" stop-color="#ffb84a"/><stop offset="1" stop-color="#aab4cf"/></linearGradient>',
        '<linearGradient id="gl"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#ffd98a" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>',
        '<radialGradient id="bg" cx=".35" cy="0" r="1"><stop offset="0" stop-color="#3a1a08"/><stop offset=".6" stop-color="#0c0709"/><stop offset="1" stop-color="#050406"/></radialGradient>',
        f'<clipPath id="all"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>',
        f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="26" fill="url(#bg)" stroke="url(#rim)" stroke-width="4"/>',
        f'<g clip-path="url(#all)"><rect class="sw" width="{W*.5:.0f}" height="{H}" fill="url(#gl)"/></g>',
    ]
    n = 0
    for i, (label, value) in enumerate(stats):
        ox, oy = (i % cols) * tw, (i // cols) * th
        digits = str(value)
        size = min(92, 250 / (len(digits) * .96))
        dw, lh = size * .96, size * 1.2
        x0 = ox + (tw - dw * len(digits)) / 2
        top = oy + 26 + (110 - lh) / 2
        out.append(f'<clipPath id="c{i}"><rect x="{ox}" y="{top}" width="{tw}" height="{lh}"/></clipPath><g clip-path="url(#c{i})">')
        for j, d in enumerate(digits):
            steps = 10 + int(d)
            end = -steps * lh
            a, b = 2 + j * 2, 20 + j * 4
            css.append(f"@keyframes k{n}{{0%,{a}%{{transform:translateY(0)}}{b}%,100%{{transform:translateY({end:.1f}px)}}}}")
            css.append(f".d{n}{{transform:translateY({end:.1f}px);animation:k{n} 12s cubic-bezier(.2,.8,.2,1) infinite}}")
            out.append(f'<g class="d{n}">')
            for s in range(steps + 1):
                cx, by = x0 + dw * (j + .5), top + s * lh + size * .95
                out.append(f'<text x="{cx:.1f}" y="{by:.1f}" font-size="{size:.1f}" fill="url(#ch)" stroke="#fff1cf" stroke-width="1">{s%10}</text>')
            out.append("</g>")
            n += 1
        out.append("</g>")
        out.append(f'<text x="{ox+tw/2}" y="{oy+172}" font-size="25" fill="#f3ead9">{label}</text>')
    css.append("@media (prefers-reduced-motion:reduce){g,.sw{animation:none!important}}")
    alt = ", ".join(f"{v} {l}" for l, v in stats)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}">'
            f'<style>{"".join(css)}</style>{"".join(out)}</svg>')


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    stats = collect() if len(sys.argv) < 3 else list(zip(["Downloads", "Sterne", "Beiträge", "Projekte"], map(int, sys.argv[2].split(","))))
    (out / "stats.svg").write_text(svg(stats, 4), encoding="utf-8")
    (out / "stats-mobile.svg").write_text(svg(stats, 2), encoding="utf-8")
    print(stats)
