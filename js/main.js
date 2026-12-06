/* Mariia Vasylieva · portfolio interactions
   No scroll listeners: IntersectionObserver drives the header state,
   reveals, stat counters and diagram draw-in. */
(function () {
  "use strict";
  var html = document.documentElement;
  html.classList.add("js");
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduced) html.classList.add("no-motion");
  var hasIO = "IntersectionObserver" in window;

  function showAll(list, cls) { list.forEach(function (el) { el.classList.add(cls); }); }

  /* Header: a sentinel at the top of the page tells us when we have scrolled */
  var header = document.querySelector(".site-header");
  if (header && hasIO) {
    var sentinel = document.createElement("div");
    sentinel.style.cssText = "position:absolute;top:0;left:0;width:1px;height:8px;";
    document.body.prepend(sentinel);
    var headerIO = new IntersectionObserver(function (entries) {
      header.classList.toggle("scrolled", !entries[0].isIntersecting);
    });
    headerIO.observe(sentinel);
  }

  /* Home page: the nav shows which section you are reading (case studies, writing, about, contact) */
  var navMap = { work: 'a[href="#work"]', writing: 'a[href="blog/"]', about: 'a[href="#about"]', contact: 'a[href="#contact"]' };
  var navLinks = document.querySelector(".nav-links");
  if (navLinks && hasIO && document.getElementById("work")) {
    var current = null;
    var setCurrent = function (id) {
      if (id === current) return;
      current = id;
      navLinks.querySelectorAll("a").forEach(function (a) { a.classList.remove("is-current"); });
      var link = id && navLinks.querySelector(navMap[id]);
      if (link) link.classList.add("is-current");
    };
    var visible = {};
    var navIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
      var order = ["contact", "about", "writing", "work"];   /* the lowest visible section wins */
      var hit = visible.end ? "contact" : null;
      if (!hit) for (var i = 0; i < order.length; i++) { if (visible[order[i]]) { hit = order[i]; break; } }
      setCurrent(hit);
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(navMap).forEach(function (id) { var s = document.getElementById(id); if (s) navIO.observe(s); });
    /* At the very bottom the short footer never reaches the middle band: mark Contact there */
    var end = document.createElement("div");
    end.style.cssText = "height:1px;";
    document.body.appendChild(end);
    new IntersectionObserver(function (entries) {
      visible.end = entries[0].isIntersecting;
      if (visible.end) setCurrent("contact");
      else navIO.takeRecords();
    }).observe(end);
  }

  /* Hero entrance: children rise one after another, about 80ms apart */
  var staggers = document.querySelectorAll("[data-stagger]");
  staggers.forEach(function (root) {
    Array.prototype.forEach.call(root.children, function (el, i) {
      el.style.transitionDelay = (i * 80) + "ms";
    });
  });
  requestAnimationFrame(function () { showAll(staggers, "in"); });

  /* Reveal once on entering the viewport */
  var reveals = document.querySelectorAll(".reveal");
  var figures = document.querySelectorAll(".diagram-figure");
  if (hasIO) {
    var revealIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          revealIO.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.05 });
    reveals.forEach(function (el) { revealIO.observe(el); });
    var figIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          figIO.unobserve(entry.target);
        }
      });
    }, { threshold: 0.25 });
    figures.forEach(function (el) { figIO.observe(el); });
  } else {
    showAll(reveals, "in");
    showAll(figures, "in");
  }

  /* Stat counters: final value is pre-rendered; animate only with motion allowed */
  var counters = document.querySelectorAll("[data-count-to]");
  function easeOut(t) { return 1 - Math.pow(1 - t, 3); }
  function run(el) {
    var to = parseFloat(el.getAttribute("data-count-to"));
    var from = parseFloat(el.getAttribute("data-count-from") || "0");
    var suffix = el.getAttribute("data-count-suffix") || "";
    var prefix = el.getAttribute("data-count-prefix") || "";
    var dec = parseInt(el.getAttribute("data-count-decimals") || "0", 10);
    var start = null, dur = 1400;
    function frame(ts) {
      if (start === null) start = ts;
      var p = Math.min(1, (ts - start) / dur);
      var v = from + (to - from) * easeOut(p);
      el.textContent = prefix + v.toFixed(dec).replace(/\B(?=(\d{3})+(?!\d))/g, ",") + suffix;
      if (p < 1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }
  if (!reduced && hasIO && counters.length) {
    var countIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { run(entry.target); countIO.unobserve(entry.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { countIO.observe(el); });
  }


  /* Intro video (click-to-play facade). Enable by removing the `hidden` attribute
     from .video-slot and setting data-youtube-id to the YouTube video ID. */
  var slot = document.querySelector(".video-slot");
  if (slot && !slot.hidden) {
    var vid = slot.getAttribute("data-youtube-id");
    if (vid) {
      var facade = slot.querySelector(".video-facade");
      var thumb = slot.querySelector(".video-facade img");
      if (thumb) thumb.src = "https://img.youtube.com/vi/" + vid + "/maxresdefault.jpg";
      if (facade) {
        facade.addEventListener("click", function () {
          var iframe = document.createElement("iframe");
          iframe.src = "https://www.youtube-nocookie.com/embed/" + vid + "?autoplay=1";
          iframe.title = "Intro video · Mariia Vasylieva";
          iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
          iframe.setAttribute("allowfullscreen", "");
          facade.replaceWith(iframe);
        });
      }
    } else {
      slot.hidden = true;
    }
  }

  /* Portrait fallback */
  var img = document.getElementById("portrait-img");
  var portrait = document.getElementById("portrait");
  if (img && portrait) {
    img.addEventListener("error", function () { portrait.classList.add("no-photo"); });
    if (img.complete && img.naturalWidth === 0) portrait.classList.add("no-photo");
  }
})();

/* Hero signature: tangled work from many sources becomes one clear structure.
   Scattered, tangled requests settle into a funnel with one outcome. Colours come from CSS vars. */
(function () {
  "use strict";
  var svg = document.getElementById("weave");
  if (!svg) return;
  var NS = "http://www.w3.org/2000/svg";
  var root = document.documentElement;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var raf = null;

  /* Hidden diagnostics: open the site with ?debug=motion to see what the animation does on this device */
  var dbgBox = null, dbgT0 = performance.now(), dbgLines = [];
  function dbg(msg) {
    if (!/[?&]debug=motion/.test(location.search)) return;
    if (!dbgBox) {
      dbgBox = document.createElement("pre");
      dbgBox.style.cssText = "position:fixed;left:8px;right:8px;bottom:8px;z-index:99;margin:0;padding:10px 12px;max-height:45vh;overflow:auto;" +
        "background:#FFFFFF;color:#14201F;font:12px/1.4 ui-monospace,Menlo,monospace;border-radius:12px;box-shadow:0 8px 24px rgb(0 0 0 / .3);white-space:pre-wrap;";
      document.body.appendChild(dbgBox);
    }
    dbgLines.push(Math.round(performance.now() - dbgT0) + "ms  " + msg);
    dbgBox.textContent = dbgLines.join("\n");
  }
  dbg("reduced-motion: " + reduced + " | visibility: " + document.visibilityState + " | prerendering: " + !!document.prerendering);
  dbg("ua: " + navigator.userAgent);

  function rng(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  function el(name, attrs, parent) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    (parent || svg).appendChild(e);
    return e;
  }
  function ease(t) { return 1 - Math.pow(1 - t, 4); }
  function inOut(t) { return t < 0.5 ? 8 * t * t * t * t : 1 - Math.pow(-2 * t + 2, 4) / 2; }
  function inOutSoft(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  /* On a phone the drawing is small, so the move is slower and softer, and the tangle's
     threads stay visible while they are pulled into place. */
  var small = window.matchMedia("(max-width: 860px)").matches;
  function lerp(a, b, t) { return a + (b - a) * t; }
  function clamp(t) { return t < 0 ? 0 : t > 1 ? 1 : t; }
  function hex(h) { h = h.replace("#", ""); return [0, 2, 4].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
  function mix(c1, c2, t) {
    var a = hex(c1), b = hex(c2);
    return "rgb(" + a.map(function (v, i) { return Math.round(lerp(v, b[i], t)); }).join(",") + ")";
  }
  function colours() {
    var s = getComputedStyle(root);
    function v(n, d) { return (s.getPropertyValue(n) || "").trim() || d; }
    return { chaos: v("--w-chaos", "#888888"), a: v("--w-a", "#00706C"), b: v("--w-b", "#1B2A4A"),
             label: v("--w-label", "#666666"), node: v("--w-node", "#FFFFFF") };
  }
  function toD(p) {
    var d = "M" + p[0].toFixed(1) + " " + p[1].toFixed(1);
    for (var i = 2; i < p.length; i += 6) {
      d += " C" + p.slice(i, i + 6).map(function (n) { return n.toFixed(1); }).join(" ");
    }
    return d;
  }
  function lerpArr(a, b, t) { return a.map(function (v, i) { return lerp(v, b[i], t); }); }
  function line(x1, y1, x2, y2) { return [x1 + (x2 - x1) / 3, y1 + (y2 - y1) / 3, x1 + 2 * (x2 - x1) / 3, y1 + 2 * (y2 - y1) / 3, x2, y2]; }
  function text(x, y, s, cls, anchor) {
    var t = el("text", { x: x, y: y, "class": cls || "w-lbl", "text-anchor": anchor || "start" });
    t.textContent = s;
    return t;
  }

  /* ---------- Variant 2: a hairball of requests settles into a funnel ---------- */
  function buildFunnel(c) {
    var r = rng(11), cols = [7, 5, 3, 1], xs = [44, 184, 324, 470], nodes = [];
    cols.forEach(function (n, k) {
      for (var j = 0; j < n; j++) {
        nodes.push({ k: k, j: j, fx: xs[k], fy: 180 + (j - (n - 1) / 2) * 46, tx: 40 + r() * 440, ty: 30 + r() * 300 });
      }
    });
    var chaosEdges = [], structEdges = [];
    var gChaos = el("g", {}), gStruct = el("g", { opacity: 0 }), gNodes = el("g", {});
    for (var e = 0; e < 34; e++) {
      var a = Math.floor(r() * nodes.length), b = Math.floor(r() * nodes.length);
      if (a === b) continue;
      chaosEdges.push({ a: nodes[a], b: nodes[b], el: el("line", { stroke: c.chaos, "stroke-width": 1.5, "stroke-opacity": 0 }, gChaos) });
    }
    var start = 0;
    cols.forEach(function (n, k) {
      if (k === cols.length - 1) { start += n; return; }
      for (var j = 0; j < n; j++) {
        var target = start + n + Math.floor(j * cols[k + 1] / n);
        structEdges.push({ a: nodes[start + j], b: nodes[target], el: el("path", { fill: "none", stroke: c.a, "stroke-width": 2.5, "stroke-linecap": "round" }, gStruct) });
      }
      start += n;
    });
    nodes.forEach(function (n, i) {
      var last = n.k === cols.length - 1;
      n.el = el("circle", { r: 0, fill: c.chaos }, gNodes);
      n.last = last;
      n.delay = i * 0.03;
    });
    function pos(n, e) { return [lerp(n.tx, n.fx, e), lerp(n.ty, n.fy, e)]; }
    function place(e) {
      nodes.forEach(function (n) { var p = pos(n, e); n.el.setAttribute("cx", p[0]); n.el.setAttribute("cy", p[1]); n.p = p; });
      chaosEdges.forEach(function (ed) {
        ed.el.setAttribute("x1", ed.a.p[0]); ed.el.setAttribute("y1", ed.a.p[1]);
        ed.el.setAttribute("x2", ed.b.p[0]); ed.el.setAttribute("y2", ed.b.p[1]);
      });
      structEdges.forEach(function (ed) {
        var a = ed.a.p, b = ed.b.p, mx = (a[0] + b[0]) / 2;
        ed.el.setAttribute("d", "M" + a[0] + " " + a[1] + " C" + mx + " " + a[1] + " " + mx + " " + b[1] + " " + b[0] + " " + b[1]);
      });
    }
    place(0);
    return {
      draw: function (t) {
        nodes.forEach(function (n) { n.el.setAttribute("r", 5 * ease(clamp((t - n.delay) * 2.5))); });
        chaosEdges.forEach(function (ed) { ed.el.setAttribute("stroke-opacity", 0.75 * clamp(t * 1.4 - 0.2)); });
      },
      morph: function (t) {
        var e = small ? inOutSoft(t) : inOut(t);
        place(e);
        var chaosLeft = small ? 1 - clamp((t - 0.45) * 2.2) : 1 - clamp(t * 1.6);
        chaosEdges.forEach(function (ed) { ed.el.setAttribute("stroke-opacity", 0.75 * chaosLeft); });
        gStruct.setAttribute("opacity", small ? clamp(t * 2 - 0.7) : clamp(t * 2 - 0.9));
        nodes.forEach(function (n) {
          n.el.setAttribute("fill", mix(c.chaos, n.last ? c.b : c.a, e));
          n.el.setAttribute("r", n.last ? lerp(5, 14, e) : lerp(5, 6, e));
        });
      },
      reveal: function () {}
    };
  }

  

  function play() {
    if (raf) cancelAnimationFrame(raf);
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    svg.style.transition = "";
    svg.style.opacity = "";
    var v = buildFunnel(colours());
    dbg("play() started, path: " + (reduced ? "CROSS-FADE (reduced motion)" : "FULL ANIMATION"));
    if (reduced) {
      /* No movement: show the tangle, then cross-fade to the funnel. */
      v.draw(1);
      svg.style.transition = "opacity 400ms linear";
      setTimeout(function () {
        svg.style.opacity = "0";
        setTimeout(function () { v.morph(1); v.reveal(1); svg.style.opacity = "1"; }, 420);
      }, 1200);
      return;
    }
    var D = 1300, H = small ? 700 : 500, M = small ? 2800 : 1800, R = 500, t0 = null, frames = 0, morphFrames = 0, maxGap = 0, last = null;
    function frame(ts) {
      if (t0 === null) t0 = ts;
      var t = ts - t0;
      frames++;
      if (last !== null && ts - last > maxGap) maxGap = ts - last;
      last = ts;
      if (t > D + H && t < D + H + M) morphFrames++;
      if (t >= D + H + M + R) dbg("animation done: " + frames + " frames in " + Math.round(t) + "ms, " + morphFrames + " frames while moving, longest gap " + Math.round(maxGap) + "ms");
      v.draw(clamp(t / D));
      if (t > D + H) v.morph(clamp((t - D - H) / M));
      if (t > D + H + M) v.reveal(clamp((t - D - H - M) / R));
      if (t < D + H + M + R) raf = requestAnimationFrame(frame);
    }
    raf = requestAnimationFrame(frame);
  }

  /* Start only when someone can see it. Safari can load a page in the background
     (address-bar preloading, tabs opened from other apps) and run the animation
     before the page is shown, so the visitor only ever saw the final funnel.
     Wait until the page is visible, not prerendering, and the drawing is on screen. */
  var started = false, onScreen = !("IntersectionObserver" in window), fontsDone = false;
  function canStart() {
    return !started && fontsDone && onScreen && document.visibilityState === "visible" && !document.prerendering;
  }
  function tryStart() {
    dbg("tryStart: fonts=" + fontsDone + " onScreen=" + onScreen + " visibility=" + document.visibilityState + " started=" + started);
    if (canStart()) { started = true; play(); }
  }

  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      onScreen = entries[0].isIntersecting;
      tryStart();
    }, { threshold: 0.35 }).observe(svg);
  }
  document.addEventListener("visibilitychange", tryStart);
  document.addEventListener("prerenderingchange", tryStart);
  /* Coming back with the Back button: Safari restores the finished page from its cache. Replay. */
  window.addEventListener("pageshow", function (e) {
    if (e.persisted) { started = false; tryStart(); }
  });

  function fontsReady() { if (!fontsDone) { fontsDone = true; tryStart(); } }
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(fontsReady);
    setTimeout(fontsReady, 1200); /* never wait on a slow font */
  } else {
    fontsReady();
  }
})();
