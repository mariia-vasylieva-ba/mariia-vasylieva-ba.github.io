# Mariia Vasylieva · BA Portfolio (v3)

Static multi-page site, live at **https://mariiavasylieva.com** (Cloudflare Workers, deployed automatically from `main` using `wrangler.jsonc`). The old address `mariia-vasylieva-ba.github.io` still works and forwards every page, including `?r=` labels, to the new domain. No build step and no JS libraries: plain HTML, one stylesheet and one small script.

## Brand

- **Colours:** petrol `#0F3D4C` (main) and raspberry `#E35D86` (accent) on a light ground `#F6F7F7`. All colours live as CSS variables at the top of `styles.css`.
- **Type:** Geist only, no italics.
- **Raspberry means a result:** it marks "fix it." in the hero, the big result on each case study tile, and the lead outcome in each "What changed" band. Everything else stays petrol and ink. No gradient text, no labels above headings (meta lines sit under the title).
- **Signature:** the home page animation, where scattered, tangled requests settle into a funnel with one outcome ("from chaos to structure"). It is drawn by `js/main.js` into `<svg id="weave">`.
- **Rules:** layout, spacing, radius and motion follow the Design Values of the [redesign skill](https://github.com/elayadesign/redesign-skill): a closed spacing scale (2 to 96px), Tailwind type and radius steps, the easing curve `cubic-bezier(0.22, 1, 0.36, 1)`, sentence case headings, no hyphens in copy.

## Structure

```
index.html                      Home: hero with funnel animation, 6 case-study tiles, About, contact
support-workload/index.html     Case study: reducing engineering support load
planning-system/index.html      Case study: planning system for the department
ai-operating-system/index.html  Case study: personal AI operating system
signing-keys-api/index.html     Case study: a client API for signing keys (Form3)
kyc-configuration/index.html    Case study: KYC configuration
disaster-recovery/index.html    Case study: disaster recovery framework
close-brothers/index.html       Tailored page for one application (noindex)
styles.css                      Shared design system: tokens at the top, one rule per thing, no override layers;
                                blog styles are appended from tools/blog/blog.css by the blog generator
assets/share-card.png           Link preview image (og:image) for the home page and the tailored notes
assets/share/                   One preview card per case study and blog page, made by tools/share/make_cards.py
js/main.js                      Header state, scroll reveals, stat counters, diagram draw-in, hero animation
js/analytics.js                 GoatCounter visit + event tracking
favicon.svg                     "MV" monogram in petrol
assets/mariia.jpg               Portrait
```

Case study URLs: `/support-workload/`, `/planning-system/`, `/ai-operating-system/`, `/signing-keys-api/`, `/kyc-configuration/`, `/disaster-recovery/`, each cleanly shareable in applications.

## What the motion layer does

The hero funnel animation on the home page, hero text rising in on load, sections fading up once as they scroll into view (IntersectionObserver, no scroll listeners), animated stat counters on each case study's "at a glance" strip, diagrams that draw themselves in, soft page fades between pages in supporting browsers, and hover and press states on tiles and buttons. Under `prefers-reduced-motion` movement becomes a plain fade and the funnel shows its final state. The site works fully with JavaScript disabled (content is pre-rendered).

## Optional switches (off by default)

**Intro video:** in `index.html`, find the `.video-slot` element in the About section. Delete the `hidden` attribute and put your YouTube video ID in `data-youtube-id` (the part after `watch?v=` in the URL). It renders as a click-to-play thumbnail using youtube-nocookie.com, so no YouTube cookies load until a visitor clicks play.

**Analytics:** every page loads `js/analytics.js`. It uses [GoatCounter](https://www.goatcounter.com) – free, cookieless, and no personal data, so the site needs no cookie banner. It is switched off until you do one thing:

1. Create a free account at goatcounter.com and pick a code (say `mariia`, giving you a dashboard at `https://mariia.goatcounter.com`).
2. Put that code between the quotes at the top of `js/analytics.js`:

```js
var GOATCOUNTER_CODE = "mariia";
```

Until that string is filled in the file does nothing at all – no requests, no errors. Once it is set you get, on every page:

- **Pageviews**, with referrer, so you can tell a LinkedIn click from a recruiter following a link in an application.
- **`contact-email` / `contact-linkedin`** events when someone clicks your email address or LinkedIn link, the signal that the site actually did its job.
- **`read-<page>`** once a visitor has scrolled through 75% of a page (`read-kyc-configuration`, `read-home`, …), which separates a real read from a bounce.
- **`ref-<label>`** when someone opens a personal link such as `https://mariiavasylieva.com/?r=payuk` (works on any page). The label sticks for the rest of that visit, so you also get `ref-payuk:read-support-workload`, `ref-payuk:contact-email` and so on. The `?r=` part is stripped from the address bar before the pageview is counted. Use lowercase letters, digits and dashes for labels; one label per company or recruiter.

**Cloudflare Web Analytics** is loaded by the same file on mariiavasylieva.com, for the overall picture: visits, referrers, countries and page speed. It is installed as a manual JS snippet (not automatic injection) so that `?me=1` switches it off too.

**Not counting yourself:** open any page once with `?me=1` (for example `https://mariiavasylieva.com/?me=1`) in each of your own browsers. That browser is never counted again; `?me=0` undoes it. It is stored per browser and per domain, so repeat it on a new domain.

Events show up under the *Events* tab of the dashboard. Your own local previews are never counted (`localhost` and `file://` are skipped), and visitors who send a Do Not Track header are skipped too.

## Blog

`/blog/` holds posts first published on LinkedIn. The pages are generated, so edit the source, not the HTML:

- `tools/blog/blog_posts.py`: one entry per post (title, date, tag, excerpt, body HTML); posts with `series=True` form the Build in public series linked from the AI OS case study
- `tools/blog/blog.css`: blog styles, copied into the end of `styles.css`
- Rebuild with `python3 tools/blog/blog_build.py .` from the repo root. It writes `blog/`, adds the Blog link to every page's menu, the Writing strip on the home page and the build diary on the AI OS case study. Safe to run again.

`tools/` is not published (see `.assetsignore`).

## Deploy

Push to `main`. Cloudflare rebuilds https://mariiavasylieva.com within a minute or two, and GitHub Pages updates the old address, which forwards visitors to the new domain. Work on a branch first if you want to look before going live: with Preview URLs switched on in Cloudflare, each branch gets its own preview link.

## Swapping the photo later

Replace `assets/mariia.jpg` with any portrait-orientation JPG of the same name.
