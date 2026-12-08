/* Hermetic Path Sound Studio — Verhalten der Seiten.
   Studio-Daten stehen in studio-config.js, die Sprecher in speakers.js. */
(function () {
  "use strict";

  var STUDIO = window.STUDIO || {};
  var UI = {
    it: { soon: "In arrivo", soonTxt: "Nuove voci in questa lingua a breve.", ask: "Chiedi disponibilità", play: "Ascolta", vat: "P.IVA", emailPh: "[email dello studio]" },
    de: { soon: "Demnächst", soonTxt: "Neue Stimmen in dieser Sprache folgen in Kürze.", ask: "Verfügbarkeit anfragen", play: "Anhören", vat: "MwSt.-Nr.", emailPh: "[Studio-E-Mail]" },
    en: { soon: "Coming soon", soonTxt: "New voices in this language are on their way.", ask: "Ask about availability", play: "Play", vat: "VAT no.", emailPh: "[studio email]" }
  };
  var LANG_NAMES = { it: "Italiano", de: "Deutsch", en: "English" };

  function each(sel, fn, root) { Array.prototype.forEach.call((root || document).querySelectorAll(sel), fn); }
  function pageOf(el) { return el.closest(".page") || document.body; }
  function langOf(el) { var l = pageOf(el).getAttribute("lang") || document.documentElement.lang || "it"; return UI[l] ? l : "it"; }
  function rootOf(el) { return pageOf(el).getAttribute("data-root") || ""; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- Kontaktangaben ---------- */
  each("[data-email]", function (a) {
    if (STUDIO.email) {
      var at = STUDIO.email.indexOf("@");
      if (a.classList.contains("mail") && at > 0) a.innerHTML = esc(STUDIO.email.slice(0, at)) + "<wbr>" + esc(STUDIO.email.slice(at));
      else a.textContent = STUDIO.email;
      a.href = "mailto:" + STUDIO.email; a.classList.remove("unset");
    }
    else if (a.hasAttribute("data-email-text")) { a.textContent = UI[langOf(a)].emailPh; a.classList.add("unset"); }
  });
  each("[data-mailto]", function (a) { if (STUDIO.email) a.href = "mailto:" + STUDIO.email; });
  each("[data-vat]", function (el) { el.textContent = STUDIO.piva ? UI[langOf(el)].vat + " " + STUDIO.piva : ""; });

  /* ---------- Porträts: Monogramm, falls das Foto fehlt ---------- */
  each(".portrait img", function (img) {
    function gone() { img.style.display = "none"; }
    if (img.complete && !img.naturalWidth) gone();
    img.addEventListener("error", gone);
  });

  /* ---------- Sprachwahl merken ---------- */
  each("[data-setlang]", function (a) {
    a.addEventListener("click", function () { try { localStorage.setItem("hp-lang", a.getAttribute("data-setlang")); } catch (e) {} });
  });

  /* ---------- Sprungmarken innerhalb einer Seite ---------- */
  each("[data-jump]", function (b) {
    b.addEventListener("click", function () {
      var t = pageOf(b).querySelector('[data-anchor="' + b.getAttribute("data-jump") + '"]');
      if (t) t.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    });
  });

  /* ---------- Höhe der Kopfzeile: der erste Bildschirm endet sauber ---------- */
  (function () {
    var head = document.querySelector(".site-head");
    if (!head) return;
    function setH() { document.documentElement.style.setProperty("--head-h", head.offsetHeight + "px"); }
    setH(); window.addEventListener("resize", setH);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(setH);
    var img = head.querySelector("img"); if (img && !img.complete) img.addEventListener("load", setH);
  })();

  /* ---------- Signallinie: läuft langsam auf allen Seiten und reagiert weich auf den Zeiger ----------
     data-scope="full"  : Startseite, Signal über die ganze Breite
     data-scope="burst" : Unterseiten, ruhige Linie mit einem Ausschlag bei data-center (0–1) */
  each("canvas[data-scope]", function (cv) {
    var ctx = cv.getContext("2d"); if (!ctx) return;
    var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var mode = cv.getAttribute("data-scope") || "full";
    var center = parseFloat(cv.getAttribute("data-center")) || 0.5;
    var w = 0, h = 0, dpr = 1, raf = 0, seen = true, color = getComputedStyle(cv).color || "#3f9b77";
    var t0 = performance.now(), last = t0;
    var px = 0, sx = 0, inside = false, boost = 0;   // Zeigerposition, geglättete Position, Stärke der Reaktion
    var TAU_IN = 0.45, TAU_OUT = 1.1, TAU_MOVE = 0.14; // Sekunden: Einblenden, Ausblenden, Nachführen
    function size() {
      var r = cv.getBoundingClientRect(); if (!r.width) return false;
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = r.width; h = r.height; cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
      return true;
    }
    function envelope(u, t) {
      if (mode === "tri") {   // drei Ausschläge unter Italiano, Deutsch, English
        var sum = 0.03;
        for (var i = 0; i < 3; i++) {
          var c = (2 * i + 1) / 6, dx = (u - c) / 0.055;
          sum += (0.62 + 0.38 * Math.sin(t * 0.5 + i * 2.1)) * Math.exp(-dx * dx);
        }
        return Math.min(1, sum);
      }
      if (mode === "burst") {
        var breathe = 0.72 + 0.28 * Math.sin(t * 0.55 + center * 9);
        var dc = (u - center) / 0.05, dd = (u - center - 0.085) / 0.022;
        var e = 0.035 + breathe * (Math.exp(-dc * dc) + 0.45 * Math.exp(-dd * dd));
        return Math.min(1, e * (0.8 + 0.2 * Math.sin(6.283 * (u * 5.1 - t * 0.12))));
      }
      var e1 = 0.5 + 0.5 * Math.sin(6.283 * (u * 1.15 - t * 0.035));
      var e2 = 0.5 + 0.5 * Math.sin(6.283 * (u * 3.4 + t * 0.06) + 1.7);
      var e3 = 0.5 + 0.5 * Math.sin(6.283 * (u * 7.3 - t * 0.09) + 0.4);
      return (0.10 + 0.9 * e1 * e1) * (0.35 + 0.65 * e2) * (0.55 + 0.45 * e3);
    }
    function draw(now) {
      raf = 0;
      if (!w && !size()) { if (!still && seen) raf = requestAnimationFrame(draw); return; }
      var dt = Math.min(0.1, (now - last) / 1000); last = now;
      var t = still ? 4 : (now - t0) / 1000;
      boost += ((inside ? 1 : 0) - boost) * (1 - Math.exp(-dt / (inside ? TAU_IN : TAU_OUT)));
      sx += (px - sx) * (1 - Math.exp(-dt / TAU_MOVE));
      var mid = h / 2, amp = h * (mode === "full" ? 0.46 : 0.48), k = w / 1200;
      var reach = w * (mode === "full" ? 0.09 : 0.07);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);
      ctx.beginPath();
      for (var x = 0; x <= w; x += 1.5) {
        var u = x / w;
        var edge = mode === "tri" ? 1 : Math.pow(Math.sin(Math.PI * u), 0.55);
        var env = envelope(u, t);
        if (boost > 0.003) { var d = (x - sx) / reach; env = Math.min(1, env + boost * 0.6 * Math.exp(-d * d)); }
        var s = 0.55 * Math.sin(u * 150 * k - t * 2.1) + 0.3 * Math.sin(u * 367 * k + t * 3.3) + 0.15 * Math.sin(u * 61 * k - t * 0.9);
        var y = mid + amp * edge * env * s;
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = color; ctx.lineWidth = 1.5; ctx.lineJoin = "round"; ctx.stroke();
      if (!still && seen) raf = requestAnimationFrame(draw);
    }
    function kick() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(draw); } }
    window.addEventListener("resize", function () { w = 0; kick(); });
    if (!still) {
      var field = cv.closest(".hero, .page-head, .langs-band") || cv;
      field.addEventListener("pointermove", function (e) {
        px = e.clientX - cv.getBoundingClientRect().left;
        if (!inside && boost < 0.05) sx = px;   // neu eintreten: Ausschlag startet beim Zeiger, nicht am alten Ort
        inside = true;
      });
      field.addEventListener("pointerleave", function () { inside = false; });
    }
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (en) { seen = en[0].isIntersecting; if (seen) { w = 0; kick(); } }).observe(cv);
    }
    kick();
  });

  /* ---------- Sprecher ---------- */
  var audio = new Audio(); audio.preload = "none";
  var current = null;
  var ICON = '<svg class="i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 1l8.5 5-8.5 5z"/></svg><svg class="i-pause" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1h3v10H2zM7 1h3v10H7z"/></svg>';

  function pick(v, l) { if (v == null) return ""; if (typeof v === "string") return v; return v[l] || v.it || v.en || v.de || ""; }
  function langsOf(sp) { return Array.isArray(sp.lang) ? sp.lang : [sp.lang || "it"]; }
  function initials(name) { return String(name || "").split(/\s+/).filter(Boolean).map(function (w) { return w[0]; }).slice(0, 2).join("").toUpperCase(); }
  function fmt(t) { if (!isFinite(t)) return "0:00"; t = Math.floor(t); return Math.floor(t / 60) + ":" + String(t % 60).padStart(2, "0"); }
  function stopAudio() { audio.pause(); if (current) current.classList.remove("playing"); current = null; }

  function voiceCard(sp, l, root) {
    var ls = langsOf(sp);
    var photo = '<span class="mono">' + esc(initials(sp.name)) + "</span>" + (sp.photo ? '<img src="' + esc(root + sp.photo) + '" alt="' + esc(sp.name) + '" loading="lazy" onerror="this.style.display=\'none\'">' : "");
    var demos = (sp.demos || []).map(function (d) {
      var title = pick(d.title, l);
      return '<li class="demo" data-src="' + esc(root + d.file) + '"><button type="button" class="play" aria-label="' + esc(UI[l].play + ": " + title) + '">' + ICON + "</button>" +
        '<span><span class="dt">' + esc(title) + '</span><span class="bar"><i></i></span></span><span class="time">0:00</span></li>';
    }).join("");
    return '<article class="voice"><div class="voice-top"><div class="portrait small">' + photo + "</div><div><h3>" + esc(sp.name) + '</h3><div class="tags">' +
      ls.map(function (x) { return "<span>" + esc(x.toUpperCase()) + "</span>"; }).join("") + "</div></div></div>" +
      (sp.voice ? '<p class="desc">' + esc(pick(sp.voice, l)) + "</p>" : "") + (demos ? '<ul class="demos">' + demos + "</ul>" : "") + "</article>";
  }
  function soonCard(code, l, contactHref) {
    return '<article class="voice soon"><div><h3 lang="' + code + '">' + LANG_NAMES[code] + '</h3><p class="desc">' + UI[l].soon + ". " + UI[l].soonTxt + "</p></div>" +
      '<a class="link" href="' + esc(contactHref) + '">' + UI[l].ask + "</a></article>";
  }

  each("[data-voices]", function (box) {
    var l = langOf(box), root = rootOf(box), contactHref = box.getAttribute("data-contact") || "#";
    var scope = pageOf(box), filter = "all";
    function render() {
      stopAudio();
      var list = (window.SPEAKERS || []).filter(function (s) { return s && s.name; });
      var html = "";
      ["it", "de", "en"].forEach(function (code) {
        if (filter !== "all" && filter !== code) return;
        var mine = list.filter(function (s) { return filter === code ? langsOf(s).indexOf(code) !== -1 : langsOf(s)[0] === code; });
        html += mine.length ? mine.map(function (s) { return voiceCard(s, l, root); }).join("") : soonCard(code, l, contactHref);
      });
      box.innerHTML = html;
      each("[data-filter]", function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-filter") === filter ? "true" : "false"); }, scope);
    }
    each("[data-filter]", function (b) { b.addEventListener("click", function () { filter = b.getAttribute("data-filter"); render(); }); }, scope);
    box.addEventListener("click", function (e) {
      var demo = e.target.closest(".demo[data-src]"); if (!demo) return;
      if (e.target.closest(".bar") && demo === current && audio.duration) {
        var r = demo.querySelector(".bar").getBoundingClientRect();
        audio.currentTime = Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * audio.duration; return;
      }
      if (!e.target.closest(".play")) return;
      if (demo === current) {
        if (audio.paused) { audio.play(); demo.classList.add("playing"); } else { audio.pause(); demo.classList.remove("playing"); }
        return;
      }
      stopAudio();
      current = demo; audio.src = demo.getAttribute("data-src");
      demo.classList.add("playing");
      var p = audio.play(); if (p && p.catch) p.catch(function () { demo.classList.remove("playing"); });
    });
    render();
  });
  audio.addEventListener("timeupdate", function () {
    if (!current) return;
    current.querySelector(".bar i").style.width = (audio.duration ? audio.currentTime / audio.duration * 100 : 0) + "%";
    current.querySelector(".time").textContent = fmt(audio.currentTime);
  });
  audio.addEventListener("loadedmetadata", function () { if (current) current.querySelector(".time").textContent = fmt(audio.duration); });
  audio.addEventListener("ended", function () { if (current) { current.classList.remove("playing"); current.querySelector(".bar i").style.width = "0"; } });
  window.__hpStopAudio = stopAudio;

  /* ---------- Katalog: Filter und Detailansicht ---------- */
  each(".cat", function (cat) {
    var site = rootOf(cat) === "../";
    var recs = Array.prototype.slice.call(cat.querySelectorAll(".rec"));
    var countEl = cat.querySelector(".cat-count");
    var fmtN = cat.getAttribute("data-count"), fmt1 = cat.getAttribute("data-count1");
    var fCat = "all", fWho = "all";
    function apply() {
      var n = 0;
      recs.forEach(function (r) {
        var ok = (fCat === "all" || r.getAttribute("data-cat") === fCat) &&
                 (fWho === "all" || (" " + r.getAttribute("data-who") + " ").indexOf(" " + fWho + " ") > -1);
        r.hidden = !ok; if (ok) n++;
      });
      if (countEl) countEl.textContent = n === 1 ? fmt1 : fmtN.replace("{n}", n);
    }
    function seg(attr, set) {
      each("[" + attr + "]", function (b) {
        b.addEventListener("click", function () {
          set(b.getAttribute(attr));
          each("[" + attr + "]", function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); }, cat);
          apply();
        });
      }, cat);
    }
    seg("data-f-cat", function (v) { fCat = v; });
    seg("data-f-who", function (v) { fWho = v; });

    var dlg = cat.querySelector(".cat-dlg");
    if (!dlg || typeof dlg.showModal !== "function") return;
    var art = dlg.querySelector(".dlg-art"), txt = dlg.querySelector(".dlg-txt"), pos = dlg.querySelector(".dlg-pos");
    var cur = null, opener = null;
    function visible() { return recs.filter(function (r) { return !r.hidden; }); }
    function show(r) {
      cur = r;
      var tone = (r.className.match(/tone-[a-z]+/) || [""])[0];
      art.className = "dlg-art " + tone;
      art.innerHTML = '<div class="sleeve">' + r.querySelector(".sleeve").innerHTML + "</div>";
      each("img", function (i) { i.loading = "eager"; }, art);
      txt.innerHTML = r.querySelector(".rec-more").innerHTML;
      var v = visible(); pos.textContent = (v.indexOf(r) + 1) + " / " + v.length;
      dlg.classList.remove("on"); void dlg.offsetWidth; dlg.classList.add("on");
      dlg.scrollTop = 0;
      if (site) { try { history.replaceState(null, "", "#k-" + r.getAttribute("data-slug")); } catch (e) {} }
    }
    function open(r, from) {
      opener = from || null; show(r);
      if (!dlg.open) dlg.showModal();
      document.documentElement.classList.add("dlg-lock");
      dlg.querySelector(".dlg-close").focus({ preventScroll: true });
      dlg.scrollTop = 0;
    }
    function step(d) { var v = visible(); if (!v.length) return; var i = v.indexOf(cur); show(v[(i + d + v.length) % v.length]); }
    dlg.addEventListener("close", function () {
      document.documentElement.classList.remove("dlg-lock");
      if (site) { try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {} }
      if (opener) opener.focus();
    });
    dlg.querySelector(".dlg-close").addEventListener("click", function () { dlg.close(); });
    dlg.querySelector(".dlg-prev").addEventListener("click", function () { step(-1); });
    dlg.querySelector(".dlg-next").addEventListener("click", function () { step(1); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { step(1); e.preventDefault(); }
      else if (e.key === "ArrowLeft") { step(-1); e.preventDefault(); }
    });
    recs.forEach(function (r) {
      var b = r.querySelector(".sleeve");
      b.addEventListener("click", function () { open(r, b); });
    });
    each("[data-k]", function (a) {
      a.addEventListener("click", function (e) {
        var t = cat.querySelector('.rec[data-slug="' + a.getAttribute("data-k") + '"]');
        if (!t) return;
        e.preventDefault();
        if (t.hidden) { each("[data-f-cat=all],[data-f-who=all]", function (b) { b.click(); }, cat); }
        open(t, a);
      });
    }, cat);
    if (site && /^#k-/.test(location.hash)) {
      var t = cat.querySelector('.rec[data-slug="' + location.hash.slice(3).replace(/[^a-z0-9-]/g, "") + '"]');
      if (t) open(t, t.querySelector(".sleeve"));
    }
  });

})();
