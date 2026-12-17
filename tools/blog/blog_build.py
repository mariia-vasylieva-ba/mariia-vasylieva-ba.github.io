"""Generate the blog into the site repo.
Usage: python3 -I blog_build.py <site_dir>
Writes blog/index.html and blog/<slug>/index.html, adds a Blog link to every
page's nav, a Writing strip on the home page, a build diary block on the AI OS
case study, and blog styles to styles.css. Safe to run more than once.
"""
import html, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog_posts import POSTS

site = sys.argv[1]
DOMAIN = "https://mariiavasylieva.com"
POSTS = sorted(POSTS, key=lambda p: p["order"], reverse=True)  # newest first
SERIES = sorted([p for p in POSTS if p.get("series")], key=lambda p: p["order"])

ARROW_R = '<svg class="ph" viewBox="0 0 256 256" aria-hidden="true"><path d="M221.66,133.66l-72,72a8,8,0,0,1-11.32-11.32L196.69,136H40a8,8,0,0,1,0-16H196.69L138.34,61.66a8,8,0,0,1,11.32-11.32l72,72A8,8,0,0,1,221.66,133.66Z"/></svg>'
ARROW_L = ARROW_R.replace('class="ph"', 'class="ph ph-flip"')
ARROW_UR = '<svg class="ph" viewBox="0 0 256 256" aria-hidden="true"><path d="M200,64V168a8,8,0,0,1-16,0V83.31L69.66,197.66a8,8,0,0,1-11.32-11.32L172.69,72H88a8,8,0,0,1,0-16H192A8,8,0,0,1,200,64Z"/></svg>'


def words(body):
    return len(re.sub(r"<[^>]+>", " ", body).split())


def head(title, desc, url, up, kind="website"):
    t, d = html.escape(title), html.escape(desc)
    # Each blog page has its own preview card, made by tools/share/make_cards.py
    card = url.replace(DOMAIN + "/", "").strip("/").replace("/", "-") or "home"
    img = f"{DOMAIN}/assets/share/{card}.png"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<script>if(/\\.github\\.io$/.test(location.hostname)){{location.replace("https://mariiavasylieva.com"+location.pathname+location.search+location.hash);}}</script>
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="{kind}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#0F3D4C">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}styles.css">
<script src="{up}js/analytics.js" defer></script>
</head>
<body>
<div class="grain" aria-hidden="true"></div>
<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header">
  <nav class="nav" aria-label="Main">
    <a class="nav-name" href="{up}">Mariia&nbsp;Vasylieva</a>
    <div class="nav-links">
      <a href="{up}#work">Work</a>
      <a href="{up}blog/" aria-current="page">Blog</a>
      <a href="{up}#about">About</a>
      <a href="#contact">Contact</a>
      <a class="nav-li" href="https://www.linkedin.com/in/mariia-vasylieva/" target="_blank" rel="noopener" aria-label="LinkedIn profile (opens in a new tab)"><span class="li-mark" aria-hidden="true">in</span><span class="li-text">LinkedIn</span></a>
    </div>
  </nav>
</header>
"""


def foot(up):
    return f"""
<footer class="site-footer" id="contact" aria-labelledby="contact-heading">
  <div class="container">
    <h2 id="contact-heading">Get in touch</h2>
    <p class="footer-line">If any of this sounds like the kind of help your team needs, I'd love to hear from you.</p>
    <div class="contact-links">
      <a class="btn-primary" href="mailto:mariia.vasilyeva@gmail.com">Email me about a role</a><span class="contact-email">mariia.vasilyeva@gmail.com</span>
      <a href="https://www.linkedin.com/in/mariia-vasylieva/" target="_blank" rel="noopener">LinkedIn{ARROW_UR}</a>
    </div>
    <p class="footer-meta">Mariia Vasylieva · Brighton, UK</p>
  </div>
</footer>

<script src="{up}js/main.js"></script>
</body>
</html>
"""


def card(p, prefix, h="h3"):
    mins = max(1, round(words(p["body"]) / 200))
    return f"""      <a class="tile post-card" href="{prefix}{p['slug']}/">
        <{h}>{html.escape(p['title'])}</{h}>
        <p>{html.escape(p['excerpt'])}</p>
        <span class="tile-meta">{p['tag']} · {p['date']} · {mins} min read</span>
        <span class="tile-cta">Read post{ARROW_R}</span>
      </a>"""


# ---------- Blog index ----------
os.makedirs(os.path.join(site, "blog"), exist_ok=True)
cards = "\n".join(card(p, "", "h2") for p in POSTS)
index = head("Blog · Mariia Vasylieva",
             "Notes from a business analyst: building my own AI tools in public, testing products, and what I'm reading and learning.",
             f"{DOMAIN}/blog/", "../") + f"""
<main id="main">
<section class="case-hero blog-hero">
  <div class="container" data-stagger>
    <h1>Notes from the messy middle</h1>
    <p class="case-lede">What I'm building, testing and learning as a business analyst: my own AI tools, built in public, and the products and books that changed how I work.</p>
  </div>
</section>
<section class="narrative reveal">
  <div class="container">
    <div class="post-grid">
{cards}
    </div>
  </div>
</section>
</main>
""" + foot("../")
open(os.path.join(site, "blog", "index.html"), "w").write(index)

# ---------- Posts ----------
for i, p in enumerate(POSTS):
    mins = max(1, round(words(p["body"]) / 200))
    url = f"{DOMAIN}/blog/{p['slug']}/"
    series = ""
    if p.get("series"):
        items = "".join(
            f'<li>{"<strong>" + html.escape(s["title"]) + "</strong> (you are here)" if s is p else f"<a href=\"../{s["slug"]}/\">{html.escape(s["title"])}</a>"}</li>'
            for s in SERIES)
        series = f"""
<aside class="series-box reveal" aria-label="Build in public series">
  <p class="series-label">Build in public</p>
  <p>This post is part of my build diary for my personal AI operating system.</p>
  <ul>{items}</ul>
  <p><a class="series-case" href="../../ai-operating-system/">Read the case study: what it does and what changed{ARROW_R}</a></p>
</aside>"""
    newer = POSTS[i - 1] if i > 0 else None
    older = POSTS[i + 1] if i + 1 < len(POSTS) else None
    pager_l = f'<a class="prev" href="../{older["slug"]}/"><span class="dir">{ARROW_L} Older post</span><span class="dest">{html.escape(older["title"])}</span></a>' if older else f'<a class="prev" href="../"><span class="dir">{ARROW_L} Back to</span><span class="dest">All posts</span></a>'
    pager_r = f'<a class="next" href="../{newer["slug"]}/"><span class="dir">Newer post {ARROW_R}</span><span class="dest">{html.escape(newer["title"])}</span></a>' if newer else f'<a class="next" href="../"><span class="dir">Back to {ARROW_R}</span><span class="dest">All posts</span></a>'
    page = head(f"{p['title']} · Mariia Vasylieva", p["excerpt"], url, "../../", "article") + f"""
<main id="main">
<article>
<header class="case-hero post-hero">
  <div class="container" data-stagger>
    <h1>{html.escape(p['title'])}</h1>
    <p class="case-meta">{p['tag']} · {p['date']} · {mins} min read</p>
  </div>
</header>
<div class="narrative">
  <div class="container">
    <div class="prose post-body">
{p['body']}
      <p class="post-origin">First posted on <a href="https://www.linkedin.com/in/mariia-vasylieva/recent-activity/all/" target="_blank" rel="noopener">LinkedIn{ARROW_UR}</a></p>
    </div>
{series}
  </div>
</div>
</article>
<nav class="pager" aria-label="Post navigation">
  <div class="container pager-grid">
    {pager_l}
    {pager_r}
  </div>
</nav>
</main>
""" + foot("../../")
    d = os.path.join(site, "blog", p["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page)

# ---------- Blog link in the nav of existing pages ----------
for root, _, files in os.walk(site):
    if "/blog" in root or "/.git" in root:
        continue
    for f in files:
        if f != "index.html":
            continue
        path = os.path.join(root, f)
        s = open(path).read()
        if 'blog/">Blog</a>' in s:
            continue
        m = re.search(r'(\n(\s*)<a href="([^"]*)#work"( aria-current="page")?>Work</a>)', s)
        if not m:
            continue
        indent, base = m.group(2), m.group(3)
        base = base.split("?")[0]
        s = s.replace(m.group(1), m.group(1) + f'\n{indent}<a href="{base}blog/">Blog</a>', 1)
        open(path, "w").write(s)

# ---------- Writing strip on the home page ----------
home_p = os.path.join(site, "index.html")
home = open(home_p).read()
latest = "\n".join(card(p, "blog/") for p in POSTS[:3])
strip = f"""<!-- ============ WRITING ============ -->
<section class="writing reveal" id="writing" aria-labelledby="writing-heading">
  <div class="container">
    <div class="writing-head">
      <h2 id="writing-heading">Writing</h2>
      <a class="writing-all" href="blog/">All posts{ARROW_R}</a>
    </div>
    <div class="post-grid post-grid--three">
{latest}
    </div>
  </div>
</section>

"""
home = re.sub(r"<!-- ============ WRITING ============ -->.*?</section>\n\n", "", home, flags=re.S)
home = home.replace("<!-- ============ ABOUT ============ -->", strip + "<!-- ============ ABOUT ============ -->", 1)
open(home_p, "w").write(home)

# ---------- Build diary on the AI OS case study ----------
cs_p = os.path.join(site, "ai-operating-system", "index.html")
cs = open(cs_p).read()
diary_items = "\n".join(
    f'        <li><a href="../blog/{s["slug"]}/">{html.escape(s["title"])}</a><span>{html.escape(s["excerpt"])}</span></li>'
    for s in SERIES)
diary = f"""<section class="narrative reveal build-diary">
  <div class="container">
    <h2>The build diary</h2>
    <div class="prose">
      <p>I wrote about each piece as I built it. The posts go into the story, the mistakes and the costs.</p>
      <ul class="diary-list">
{diary_items}
      </ul>
    </div>
  </div>
</section>

"""
cs = re.sub(r'<section class="narrative reveal build-diary">.*?</section>\n\n', "", cs, flags=re.S)
cs = cs.replace('<nav class="pager"', diary + '<nav class="pager"', 1)
open(cs_p, "w").write(cs)

# ---------- Blog styles ----------
css_p = os.path.join(site, "styles.css")
css = open(css_p).read()
css = re.sub(r"\n/\* ---------- Blog ---------- \*/.*?/\* ---------- End blog ---------- \*/\n", "\n", css, flags=re.S)
css += open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog.css")).read()
open(css_p, "w").write(css)

print("blog built:", len(POSTS), "posts")
