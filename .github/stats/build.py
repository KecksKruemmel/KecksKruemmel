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


def svg(stats, cols):
    font = base64.b64encode((HERE / "font.ttf").read_bytes()).decode()
    tw, th = (300, 230) if cols == 4 else (300, 210)
    rows = (len(stats) + cols - 1) // cols
    W, H = tw * cols, th * rows
    size = 104
    dw, lh = size * 0.62, size * 1.15
    css = [
        f"@font-face{{font-family:KP;src:url(data:font/ttf;base64,{font}) format('truetype')}}",
        "text{font-family:KP,monospace;text-anchor:middle}",
    ]
    out = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="#090a0d" stroke="#262a32" stroke-width="2"/>']
    for x in range(12, W, 24):
        for y in range(12, H, 24):
            out.append(f'<rect x="{x}" y="{y}" width="3" height="3" fill="#F59E0B" opacity=".09"/>')
    n = 0
    for i, (label, value) in enumerate(stats):
        ox, oy = (i % cols) * tw, (i // cols) * th
        digits = str(value)
        x0 = ox + (tw - dw * len(digits)) / 2
        top = oy + 28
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
                out.append(f'<text x="{cx+6:.1f}" y="{by+6:.1f}" font-size="{size}" fill="#925406">{s%10}</text>')
                out.append(f'<text x="{cx:.1f}" y="{by:.1f}" font-size="{size}" fill="#f3f4f8">{s%10}</text>')
            out.append("</g>")
            n += 1
        out.append("</g>")
        out.append(f'<text x="{ox+tw/2}" y="{oy+188}" font-size="38" fill="#F59E0B">{label}</text>')
    css.append("@media (prefers-reduced-motion:reduce){g{animation:none!important}}")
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
