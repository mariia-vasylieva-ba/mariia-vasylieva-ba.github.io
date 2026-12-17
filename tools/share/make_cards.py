"""Make a link preview card (og:image, 1200x630) for each page, in the site brand,
and point each page's og:image / twitter:image at its own card.

Usage, from the repo root:
  python3 tools/share/make_cards.py <path to Geist font folder>
Needs Python Playwright with Chrome. The Geist .ttf files come from the
`geist` npm package (dist/fonts/geist-sans). Cards go to assets/share/.
Pages not listed here keep the general card, assets/share-card.png.
"""
import html, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "blog"))
from blog_posts import POSTS  # noqa: E402

FONT_DIR = os.path.abspath(sys.argv[1])
ROOT = os.getcwd()
OUT = os.path.join(ROOT, "assets", "share")
DOMAIN = "https://mariiavasylieva.com"

# page path -> (label, title, result line or None)
CASES = {
    "support-workload/index.html": ("Case study · Form3", "Reducing engineering support load",
                                    "Support work: 10 → 2 developer days a month"),
    "planning-system/index.html": ("Case study · Form3", "A planning system for the whole department",
                                   "One planning view for a 9-team department"),
    "signing-keys-api/index.html": ("Case study · Form3", "A client API for signing keys",
                                    "Shipped in the next release, not in about a year"),
    "disaster-recovery/index.html": ("Case study · Form3", "Disaster recovery framework",
                                     "The guide behind Form3's resilience testing"),
    "kyc-configuration/index.html": ("Case study · Luxoft", "KYC configuration across 20+ countries",
                                     "One questionnaire platform, 20+ jurisdictions"),
    "ai-operating-system/index.html": ("Case study · Personal project", "A personal AI operating system",
                                       "Job application: about an hour → under 10 minutes"),
    "blog/index.html": ("Blog", "Notes from the messy middle",
                        "What I'm building, testing and reading"),
}

# Numbers from each case study's "at a glance" strip, with short labels for the card
STATS = {
    "support-workload/index.html": [("10 → 2", "developer days a month on support"), ("4,000+", "Slack queries analysed"), ("2 hrs", "analysis per team, down from 2 months")],
    "planning-system/index.html": [("9", "teams planning on one system"), ("2 hrs", "to answer a data request, vs ~1 week"), ("12 mo", "as the department's standard")],
    "signing-keys-api/index.html": [("2 days", "estimate, vs ~2 months for full key management"), ("~20", "keys outside policy, fixed before release"), ("1st", "client-facing API from the Platform team")],
    "disaster-recovery/index.html": [("1", "guide for DR scenarios and behaviour"), ("2", "major cloud outages in 2025"), ("0", "customer impact, as Form3 reported")],
    "kyc-configuration/index.html": [("20+", "jurisdictions configured"), ("2", "regions: LATAM and APAC"), ("1", "BPMN platform for every country")],
    "ai-operating-system/index.html": [("15 min", "for two tailored applications, was ~1 hour each"), ("31", "applications in October and early November"), ("£38", "a month to run")],
}
for p in POSTS:
    CASES[f"blog/{p['slug']}/index.html"] = (f"Blog · {p['tag']}", p["title"], None)


def funnel_svg():
    cols, xs = [7, 5, 3, 1], [0, 116, 232, 352]
    pts = [[(xs[k], (j - (n - 1) / 2) * 38) for j in range(n)] for k, n in enumerate(cols)]
    paths, dots = [], []
    for k in range(3):
        a, b = pts[k], pts[k + 1]
        for j, (x1, y1) in enumerate(a):
            x2, y2 = b[min(len(b) - 1, round(j * (len(b) - 1) / max(1, len(a) - 1)))]
            mx = (x1 + x2) / 2
            paths.append(f'<path d="M{x1} {y1} C{mx} {y1} {mx} {y2} {x2} {y2}"/>')
    for k, col in enumerate(pts[:-1]):
        for x, y in col:
            dots.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#FFFFFF"/>')
    end = pts[-1][0]
    dots.append(f'<circle cx="{end[0]}" cy="{end[1]}" r="11" fill="#F07A9E"/>')
    return (f'<svg width="380" height="280" viewBox="-12 -140 380 280">'
            f'<g fill="none" stroke="#FFFFFF" stroke-width="2" stroke-opacity="0.9">{"".join(paths)}</g>{"".join(dots)}</svg>')


def stats_html(label, title, stats):
    size = 56 if len(title) <= 34 else 48
    cells = "".join(
        f'<div class="st"><b>{html.escape(n)}</b><span>{html.escape(t)}</span></div>' for n, t in stats)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: G; src: url("file://{FONT_DIR}/Geist-Medium.ttf"); font-weight: 500; }}
@font-face {{ font-family: G; src: url("file://{FONT_DIR}/Geist-SemiBold.ttf"); font-weight: 600; }}
@font-face {{ font-family: G; src: url("file://{FONT_DIR}/Geist-Regular.ttf"); font-weight: 400; }}
html, body {{ margin: 0; }}
body {{ width: 1200px; height: 630px; background: #0F3D4C; color: #FFFFFF; font-family: G, sans-serif; position: relative; overflow: hidden; }}
.who {{ position: absolute; left: 72px; top: 56px; }}
.who b {{ display: block; font-weight: 600; font-size: 24px; line-height: 30px; }}
.who span {{ display: block; margin-top: 4px; font-size: 20px; line-height: 26px; color: #9FB4BB; }}
.mark {{ position: absolute; right: 64px; top: 40px; transform: scale(0.62); transform-origin: top right; }}
.main {{ position: absolute; left: 72px; top: 176px; width: 820px; }}
.label {{ font-weight: 500; font-size: 22px; line-height: 28px; color: #F07A9E; margin: 0 0 12px; }}
h1 {{ margin: 0; font-weight: 600; font-size: {size}px; line-height: 1.08; letter-spacing: -0.03em; text-wrap: balance; }}
.stats {{ position: absolute; left: 72px; right: 72px; bottom: 64px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px; padding-top: 24px; border-top: 3px solid #F07A9E; }}
.st b {{ display: block; font-weight: 600; font-size: 52px; line-height: 56px; letter-spacing: -0.03em; white-space: nowrap; }}
.st span {{ display: block; margin-top: 8px; font-size: 20px; line-height: 26px; color: #C9D6DA; }}
.url {{ position: absolute; right: 72px; bottom: 24px; font-size: 18px; line-height: 22px; color: #9FB4BB; }}
</style></head><body>
<div class="who"><b>Mariia Vasylieva</b><span>Senior business analyst · data, process redesign and AI automation</span></div>
<div class="mark">{funnel_svg()}</div>
<div class="main"><p class="label">{html.escape(label)}</p><h1>{html.escape(title)}</h1></div>
<div class="stats">{cells}</div>
<div class="url">mariiavasylieva.com</div>
</body></html>"""


def card_html(label, title, result):
    size = 64 if len(title) <= 34 else 56 if len(title) <= 52 else 48
    res = f'<p class="res">{html.escape(result)}</p>' if result else ""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: G; src: url("file://{FONT_DIR}/Geist-Medium.ttf"); font-weight: 500; }}
@font-face {{ font-family: G; src: url("file://{FONT_DIR}/Geist-SemiBold.ttf"); font-weight: 600; }}
@font-face {{ font-family: G; src: url("file://{FONT_DIR}/Geist-Regular.ttf"); font-weight: 400; }}
html, body {{ margin: 0; }}
body {{ width: 1200px; height: 630px; background: #0F3D4C; color: #FFFFFF; font-family: G, sans-serif; position: relative; overflow: hidden; }}
.who {{ position: absolute; left: 80px; top: 72px; }}
.who b {{ display: block; font-weight: 600; font-size: 26px; line-height: 32px; }}
.who span {{ display: block; margin-top: 6px; font-size: 22px; line-height: 28px; color: #9FB4BB; }}
.main {{ position: absolute; left: 80px; bottom: 96px; width: 660px; }}
.label {{ font-weight: 500; font-size: 22px; line-height: 28px; color: #F07A9E; margin: 0 0 16px; }}
h1 {{ margin: 0; font-weight: 600; font-size: {size}px; line-height: 1.08; letter-spacing: -0.03em; text-wrap: balance; }}
.res {{ margin: 22px 0 0; font-weight: 500; font-size: 26px; line-height: 34px; color: #FFFFFF; opacity: 0.86; }}
.res::before {{ content: ""; display: inline-block; width: 28px; height: 4px; border-radius: 4px; background: #F07A9E; margin-right: 14px; vertical-align: 7px; }}
.mark {{ position: absolute; right: 72px; top: 150px; }}
.url {{ position: absolute; right: 80px; bottom: 48px; font-size: 20px; line-height: 24px; color: #9FB4BB; }}
</style></head><body>
<div class="who"><b>Mariia Vasylieva</b><span>Senior business analyst · data, process redesign and AI automation</span></div>
<div class="mark">{funnel_svg()}</div>
<div class="main"><p class="label">{html.escape(label)}</p><h1>{html.escape(title)}</h1>{res}</div>
<div class="url">mariiavasylieva.com</div>
</body></html>"""


def name_for(page):
    d = os.path.dirname(page)
    return d.replace("/", "-") or "home"


def main():
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, "_card.html")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        for page, (label, title, result) in CASES.items():
            if page in STATS:
                open(tmp, "w").write(stats_html(label, title, STATS[page]))
                result = "; ".join(f"{n} {t}" for n, t in STATS[page])
            else:
                open(tmp, "w").write(card_html(label, title, result))
            pg.goto("file://" + tmp)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(150)
            out = os.path.join(OUT, name_for(page) + ".png")
            pg.screenshot(path=out, type="png")
            point_page(page, name_for(page) + ".png", f"{label}: {title}" + (f". {result}" if result else ""))
            print("card:", out)
        b.close()
    os.remove(tmp)


def point_page(page, png, alt):
    path = os.path.join(ROOT, page)
    s = open(path).read()
    url = f"{DOMAIN}/assets/share/{png}"
    s = re.sub(r'(<meta property="og:image" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), s, count=1)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")', lambda m: m.group(1) + html.escape(alt, quote=True) + m.group(2), s, count=1)
    open(path, "w").write(s)


if __name__ == "__main__":
    main()
