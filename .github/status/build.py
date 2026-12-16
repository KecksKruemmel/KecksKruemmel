"""Baut das Serverbadge (online oder offline, ohne Spielerzahl). Laeuft in GitHub Actions."""
import json, pathlib, sys, urllib.request

URL = "https://api.mcstatus.io/v2/status/java/kecks-network.mctun.net"
req = urllib.request.Request(URL, headers={"User-Agent": "KecksKruemmel profile status badge"})
with urllib.request.urlopen(req, timeout=30) as r:  # API Fehler: Abbruch, altes Badge bleibt stehen
    online = json.load(r)["online"]
if not isinstance(online, bool):
    sys.exit(f"Unerwartete Antwort: {online!r}")

text, color = ("online", "#22c55e") if online else ("offline", "#6b7280")
w = 74 if online else 76
pulse = ('<circle cx="13" cy="10" r="3.5" fill="#fff"><animate attributeName="r" values="3.5;8" dur="1.6s" repeatCount="indefinite"/>'
         '<animate attributeName="opacity" values=".7;0" dur="1.6s" repeatCount="indefinite"/></circle>') if online else ""
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="Kecks Network ist {text}">'
       f'<rect width="{w}" height="20" fill="{color}"/>{pulse}<circle cx="13" cy="10" r="3.5" fill="#fff"/>'
       f'<text x="24" y="14" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" fill="#fff">{text}</text></svg>')
out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
(out / "status.svg").write_text(svg, encoding="utf-8")
print(text)
