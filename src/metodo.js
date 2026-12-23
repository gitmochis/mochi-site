// Animações das páginas do método (documento de 23/12): 2.1, 3.1–3.6, 4.1, 4.2, 5.1–5.3.
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { CustomEase } from "gsap/CustomEase";

gsap.registerPlugin(ScrollTrigger, CustomEase);
CustomEase.create("std", "0.22, 1, 0.36, 1");
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
const hover = matchMedia("(hover: hover)").matches;
const U = () => innerWidth / 1470;
const still = () => reduced || innerWidth < 768; // sem pin
const clamp = (a, b, v) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;

/* animações contínuas pausam fora da tela */
function loops() {
  const io = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle("is-off", !e.isIntersecting)), { rootMargin: "80px" });
  $$("[data-loop]").forEach((el) => { el.classList.add("is-off"); io.observe(el); });
}

/* 3.4 · B04 Branding Book: a sequência inteira segue o progresso do scroll */
function brandingBook() {
  const vis = $("[data-bb-vis]");
  if (!vis) return;
  if (still()) { vis.classList.add("is-static"); return; }
  const pages = $$("[data-bb]", vis);
  // posições (centro y no quadro de 740): saiu por cima · fundo · frente · embaixo
  const Y = [-260, 290, 490, 1010];
  const place = (p) => {
    const u = U();
    pages.forEach((el, i) => {
      // i=0 (cores) começa no fundo, i=1 (tipografia) na frente, as demais embaixo
      const pos = clamp(0, 3, i - p + 1);                     // 0 saiu · 1 fundo · 2 frente · 3 embaixo
      const a = Math.floor(pos), t = pos - a;
      const y = a >= 3 ? Y[3] : lerp(Y[a], Y[a + 1], t);
      // cores e tipografia abrem a 100%; quem sai da frente perde opacidade enquanto sobe
      const back = i === 0 && p < 1 ? 1 : .45;
      const op = pos >= 2 ? 1 : pos >= 1 ? lerp(back, 1, pos - 1) : (i === 0 ? 1 : .45);
      const h = el.offsetHeight;
      el.style.transform = `translate3d(0,${y * u - h / 2}px,0) rotate(${getComputedStyle(el).getPropertyValue("--r")}deg)`;
      el.firstElementChild.style.opacity = op; el.style.opacity = clamp(0, 1, pos * 1.6); el.style.zIndex = i + 1;
    });
  };
  place(0);
  Promise.all($$("img", vis).map((im) => (im.decode ? im.decode().catch(() => {}) : 0))).then(() => ScrollTrigger.refresh());
  const tl = { p: 0 };
  ScrollTrigger.create({
    trigger: vis, start: "center center", end: () => "+=" + innerHeight * 2.4, pin: true, anticipatePin: 1, invalidateOnRefresh: true,
    onUpdate: (st) => { tl.p = st.progress * 3; place(tl.p); }, onRefresh: (st) => place(st.progress * 3),
  });
}

/* 4.1 · C02: o site sobe e sai; a plataforma cresce e assume o centro */
function siteWindow() {
  const win = $("[data-c2]");
  if (!win) return;
  if (still()) { win.classList.add("is-static"); return; }
  const f = $("[data-c2-front]", win), b = $("[data-c2-back]", win);
  const draw = (p) => {
    const u = U(), H = win.clientHeight, W = win.clientWidth, fh = f.offsetHeight, bh = b.offsetHeight, bw = b.offsetWidth;
    const vis = Math.min(H, innerHeight - 24 * u);           // parte visível da janela presa
    const sc = Math.min((1206 * u) / bw, (vis - 24 * u) / bh, W / bw); // tamanho final inteiro, sem corte
    const yEnd = (H - bh * sc) / 2;
    const e = clamp(0, 1, p / .86);                          // no fim, um respiro com a plataforma parada
    f.style.transform = `translate3d(0,${lerp(280 * u, -(fh + 40 * u), e)}px,0)`;
    b.style.transform = `translate3d(0,${lerp(124 * u, yEnd, e)}px,0) scale(${lerp(1, sc, e)})`;
  };
  draw(0);
  Promise.all([f, b].map((im) => im.decode().catch(() => {}))).then(() => { draw(0); ScrollTrigger.refresh(); });
  ScrollTrigger.create({
    trigger: win, start: "center center", end: () => "+=" + innerHeight * 1.3, pin: true, anticipatePin: 1, invalidateOnRefresh: true,
    onUpdate: (st) => draw(st.progress), onRefresh: (st) => draw(st.progress),
  });
}

/* 5.1 · D01: arco de telas preso ao scroll */
function arc() {
  const pin = $("[data-d1-pin]");
  if (!pin) return;
  if (still()) { pin.classList.add("is-static"); return; }
  const stage = $("[data-d1-stage]", pin), cards = $$("[data-d1]", pin).map((el) => ({ el, card: $(".d1-card", el), cap: $("figcaption", el) }));
  const X = [0, 360, 590, 760], R = [0, 32, 60, 74], O = [1, 1, 1, 0], C = [1, .45, 0, 0];
  const at = (T, d) => { const a = Math.min(3, Math.abs(d)), i = Math.min(2, Math.floor(a)); return lerp(T[i], T[i + 1], a - i); };
  const draw = (p) => {
    const u = U(), c = 2 + p * 2;
    cards.forEach(({ el, card, cap }, i) => {
      const d = i - c, s = Math.sign(d);
      el.style.transform = `translate3d(${s * at(X, d) * u}px,0,0)`;
      card.style.transform = `rotateY(${s * at(R, d)}deg)`;
      card.style.opacity = at(O, d); cap.style.opacity = at(C, d);
      el.style.zIndex = 10 - Math.round(Math.abs(d)); el.style.visibility = Math.abs(d) >= 3 ? "hidden" : "visible";
    });
  };
  const fit = () => {
    const h = 812 * U(), k = Math.min(1, (innerHeight - 16) / h);
    pin.style.height = `${h * k}px`; stage.style.transform = k < 1 ? `scale(${k})` : ""; stage.style.top = `${(h * k - h) / 2}px`;
  };
  fit(); draw(0);
  ScrollTrigger.addEventListener("refreshInit", fit);
  // encaixe: ao parar, vai até a etapa mais próxima em ~300 ms
  let idle = 0;
  ScrollTrigger.create({
    trigger: pin, start: "center center", end: () => "+=" + innerHeight * 1.4, pin: true, anticipatePin: 1, invalidateOnRefresh: true,
    onRefresh: (s) => draw(s.progress),
    onUpdate: (s) => {
      draw(s.progress);
      clearTimeout(idle);
      idle = setTimeout(() => {
        if (!s.isActive || s.progress <= 0 || s.progress >= 1) return;
        const y = s.start + (Math.round(s.progress * 2) / 2) * (s.end - s.start);
        if (Math.abs(scrollY - y) > 2) window.__lenis ? window.__lenis.scrollTo(y, { duration: .3, easing: (t) => 1 - Math.pow(1 - t, 3) }) : scrollTo({ top: y, behavior: "smooth" });
      }, 130);
    },
  });
}

/* 3.1 · pulso mais forte ao escolher um pilar */
function pulse() {
  const el = $("[data-pulse]");
  if (!el || reduced) return;
  let on = -1, tw;
  $$("[data-pil]").forEach((b, i) => { if (b.classList.contains("is-on")) on = i; });
  new MutationObserver(() => {
    const i = $$("[data-pil]").findIndex((b) => b.classList.contains("is-on"));
    if (i === on || i < 0) return;
    on = i; tw && tw.kill();
    tw = gsap.timeline().to(el, { scale: 1.045, duration: .4, ease: "std" }).to(el, { scale: 1, duration: .6, ease: "sine.inOut" });
  }).observe($("[data-pillars]"), { subtree: true, attributes: true, attributeFilter: ["class"] });
}

/* 3.5 · B05: a posição do cursor escolhe o quadro do vídeo */
function avatar() {
  const sec = $("[data-avatar]");
  if (!sec) return;
  const face = $(".av-face", sec), v = $("[data-avatar-video]", sec);
  if (reduced) { v.remove(); return; } // imagem frontal parada
  if (!hover) $(".av-h", sec).textContent = "Deslize o dedo para girar o avatar";
  const FRONT = 3.75;
  let last = 7.9, goal = FRONT, cur = FRONT, raf = 0, near = false;
  const tick = () => {
    raf = 0;
    cur += (goal - cur) * .16;
    if (Math.abs(goal - cur) < .012) cur = goal;
    if (!v.seeking && Math.abs(v.currentTime - cur) > .02) v.currentTime = cur; // só o alvo mais recente
    if (cur !== goal || Math.abs(v.currentTime - cur) > .03) raf = requestAnimationFrame(tick);
  };
  const run = () => { if (!raf && v.readyState >= 2) raf = requestAnimationFrame(tick); };
  const show = () => { v.pause(); face.classList.add("is-ready"); };
  const init = () => { last = Math.max(.5, v.duration - .08); v.currentTime = FRONT; v.addEventListener("seeked", show, { once: true }); };
  v.readyState >= 1 ? init() : v.addEventListener("loadedmetadata", init, { once: true });
  v.addEventListener("error", (e) => {
    face.classList.remove("is-ready");
    if (e.target !== v || !v.src.startsWith("blob:")) return; // sem vídeo: fica a imagem frontal
    v.removeAttribute("src"); v.load(); v.addEventListener("loadedmetadata", init, { once: true }); // blob bloqueado: volta ao arquivo direto
  }, true);
  // baixa o arquivo inteiro para a navegação entre quadros não depender do servidor
  const io = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting || near) return;
    near = true; io.disconnect();
    const type = v.canPlayType("video/mp4; codecs=\"avc1.64001f\"") ? "mp4" : "webm";
    const src = $(`source[src*="${type}"]`, v);
    src && fetch(src.src).then((r) => (r.ok ? r.blob() : Promise.reject())).then((bl) => {
      const at = cur; v.src = URL.createObjectURL(bl);
      v.addEventListener("loadedmetadata", () => { last = Math.max(.5, v.duration - .08); v.currentTime = at; v.addEventListener("seeked", () => { show(); run(); }, { once: true }); }, { once: true });
    }).catch(() => {});
  }, { rootMargin: "1200px" });
  io.observe(sec);
  // toque: ao aparecer, o avatar olha para os lados uma vez; depois segue o dedo (a rolagem vertical continua livre)
  let touched = false;
  if (!hover) {
    const hint = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      hint.disconnect();
      [[1.4, 400], [6.4, 1300], [FRONT, 2500]].forEach(([g, t]) => setTimeout(() => { if (!touched) { goal = g; run(); } }, t));
    }, { threshold: .7 });
    hint.observe(face);
    face.addEventListener("pointerdown", () => { touched = true; });
    face.addEventListener("pointercancel", () => { goal = FRONT; run(); });
    face.addEventListener("pointerup", () => { goal = FRONT; run(); });
  }
  (hover ? sec : face).addEventListener("pointermove", (e) => {
    const b = sec.getBoundingClientRect(), x = clamp(0, 1, (e.clientX - b.left) / b.width);
    goal = x < .5 ? lerp(0, FRONT, x * 2) : lerp(FRONT, last, (x - .5) * 2);
    run();
  });
  sec.addEventListener("pointerleave", () => { goal = FRONT; run(); });
  sec.__avatar = () => ({ goal, cur, t: v.currentTime, ready: face.classList.contains("is-ready") });
}

/* 3.3 · B03: linha da aba, galeria com encaixe e abas sincronizadas */
export function identity() {
  const sec = $("[data-id]");
  if (!sec) return;
  const tabs = $$("[data-id-tab]", sec), panes = $$("[data-id-pane]", sec), box = $(".id-tabs", sec);
  const rail = $("[data-rail]", sec), tr = $("[data-rail-track]", sec), slides = $$(".id-slide", tr);
  const ind = Object.assign(document.createElement("span"), { className: "id-ind" }); box.appendChild(ind);
  let cur = 0, x = 0, min = 0;
  const stops = () => slides.map((s) => clamp(min, 0, -(s.offsetLeft - slides[0].offsetLeft)));
  const line = () => { ind.style.width = `${tabs[cur].offsetWidth}px`; ind.style.transform = `translateX(${tabs[cur].offsetLeft}px)`; };
  const move = (v, d = .6) => { x = v; gsap.to(tr, { x, duration: reduced ? 0 : d, ease: "std", overwrite: true }); };
  const pick = (i, go = true) => {
    if (i !== cur) {
      cur = i;
      tabs.forEach((t, k) => { t.classList.toggle("is-on", k === i); t.setAttribute("aria-selected", String(k === i)); t.tabIndex = k === i ? 0 : -1; });
      panes.forEach((p, k) => { p.classList.toggle("is-on", k === i); p.setAttribute("aria-hidden", String(k !== i)); });
      line();
    }
    if (go) move(stops()[i]);
  };
  const measure = () => { min = Math.min(0, rail.clientWidth - tr.scrollWidth - parseFloat(getComputedStyle(rail).paddingLeft) * 2); line(); x = stops()[cur]; gsap.set(tr, { x }); };
  panes.forEach((p, k) => { p.hidden = false; p.setAttribute("aria-hidden", String(k !== 0)); });
  measure(); addEventListener("resize", measure); addEventListener("load", measure);
  tabs.forEach((t, i) => {
    t.addEventListener("click", () => pick(i));
    t.addEventListener("keydown", (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); const n = clamp(0, tabs.length - 1, cur + d); pick(n); tabs[n].focus(); } });
  });
  const nearest = (v) => { const s = stops(); return s.reduce((b, q, i) => (Math.abs(q - v) < Math.abs(s[b] - v) ? i : b), 0); };
  let down = false, sx = 0, st = 0, lx = 0, lt = 0, vx = 0;
  rail.addEventListener("pointerdown", (e) => { down = true; gsap.killTweensOf(tr); st = x = gsap.getProperty(tr, "x"); sx = lx = e.clientX; lt = e.timeStamp; vx = 0; rail.classList.add("is-drag"); rail.setPointerCapture(e.pointerId); });
  rail.addEventListener("pointermove", (e) => { if (!down) return; const dt = e.timeStamp - lt; if (dt > 0) vx = .7 * ((e.clientX - lx) / dt) + .3 * vx; lx = e.clientX; lt = e.timeStamp; x = clamp(min - 70, 70, st + e.clientX - sx); gsap.set(tr, { x }); });
  const up = () => { if (!down) return; down = false; rail.classList.remove("is-drag"); pick(nearest(x + vx * 260)); };
  rail.addEventListener("pointerup", up); rail.addEventListener("pointercancel", up);
  rail.addEventListener("keydown", (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); pick(clamp(0, slides.length - 1, cur + d)); } });
  let wt;
  rail.addEventListener("wheel", (e) => { if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return; e.preventDefault(); e.stopPropagation(); x = clamp(min, 0, x - e.deltaX); gsap.set(tr, { x }); clearTimeout(wt); wt = setTimeout(() => pick(nearest(x)), 110); }, { passive: false });
}

/* 4.2 · C04: círculos em onda, etiqueta, linha, ponto e fases */
function channels() {
  const area = $("[data-c4-area]");
  if (!area) return;
  const cs = $$("[data-c4]", area), tag = $("[data-c4-tag]", area), txt = $("[data-c4-text]", area), line = $("[data-c4-line]", area), dot = $("[data-c4-dot]", area), bar = $(".c4-bar", area), phs = $$("[data-ph]", area);
  const row = $(".c4-row", area), box = $("[data-c4-scroll]");
  const slide = innerWidth < 768;                          // celular: a faixa desliza e o círculo ativo acompanha
  const home = slide ? 0 : 10;
  const cu = () => area.clientWidth / 1326;
  const TXT = (i) => (i === 0 ? "Atrai o público" : i <= 5 ? "Isca digital" : i <= 7 ? "Leva ao contato" : i === 8 ? "Converte" : i === 9 ? "Equipe com autonomia" : "Projeto no ar");
  const PH = (i) => (i <= 5 ? 0 : i <= 8 ? 1 : 2);
  const y = cs.map((c) => gsap.quickTo(c, "y", { duration: .35, ease: "std" })), sc = cs.map((c) => gsap.quickTo($(".c4-c", c), "scale", { duration: .35, ease: "std" }));
  const cx = (i) => (i * 121.45 + 55.75) * cu();
  let cur = 10, shown = "Projeto no ar";
  const width = (s) => { const m = tag.cloneNode(true); m.style.cssText = "position:absolute;visibility:hidden;width:auto;transform:none"; m.firstElementChild.textContent = s; m.firstElementChild.style.opacity = 1; area.appendChild(m); const w = m.firstElementChild.offsetWidth + 50 * cu(); m.remove(); return Math.ceil(w); };
  const label = (i, d) => {
    const s = TXT(i), w = width(s), x = clamp(0, area.clientWidth - w, cx(i) - w / 2);
    gsap.to(tag, { x, width: w, duration: d, ease: "std", overwrite: true });
    gsap.to([line, dot], { x: cx(i), duration: d, ease: "std", overwrite: "auto" });
    if (s === shown) return;
    shown = s;
    if (reduced) { txt.textContent = s; return; }
    gsap.to(txt, { opacity: 0, duration: .075, overwrite: true, onComplete: () => { txt.textContent = s; gsap.to(txt, { opacity: 1, duration: .075 }); } });
  };
  const wave = (f, on) => cs.forEach((_, i) => { // f = posição contínua do cursor em "círculos"
    const d = Math.abs(i - f), L = [14, 7, 3, 0], a = Math.min(2, Math.floor(d)), lift = !on || d >= 3 ? 0 : lerp(L[a], L[a + 1], d - a);
    if (reduced) return; y[i](-lift * cu()); sc[i](on ? 1 + .06 * Math.max(0, 1 - d) : 1);
  });
  const active = (i, d = .35) => {
    const was = PH(cur), now = PH(i);
    if (i !== cur) { cs[cur].classList.remove("is-on"); cs[cur].setAttribute("aria-selected", "false"); cs[cur].tabIndex = -1; cur = i; cs[i].classList.add("is-on"); cs[i].setAttribute("aria-selected", "true"); cs[i].tabIndex = 0; }
    label(i, reduced ? 0 : d);
    phs.forEach((p, k) => p.classList.toggle("is-on", k === now));
    dot.classList.toggle("is-dark", now === 0);
    if (was !== now && !reduced) gsap.fromTo(dot, { scale: 1 }, { scale: 1.45, duration: .18, yoyo: true, repeat: 1, ease: "sine.inOut" });
  };
  const rest = () => { bar.classList.remove("is-live"); wave(0, false); active(home, .5); };
  const enter = () => { bar.classList.add("is-live"); };
  const at = (e) => { const b = row.getBoundingClientRect(); return clamp(0, 10, ((e.clientX - b.left) / cu() - 55.75) / 121.45); };
  if (hover) {
    row.addEventListener("pointermove", (e) => { if (e.pointerType === "touch") return; enter(); const f = at(e); wave(f, true); const i = Math.round(f); if (i !== cur) active(i); });
    row.addEventListener("pointerleave", () => { if (!row.contains(document.activeElement) || !document.activeElement.matches(":focus-visible")) rest(); });
  }
  cs.forEach((c, i) => {
    c.addEventListener("click", () => { if (slide) { box.scrollTo({ left: (i / 10) * (box.scrollWidth - box.clientWidth), behavior: reduced ? "auto" : "smooth" }); return; } enter(); wave(i, true); active(i); });
    c.addEventListener("focus", () => { if (c.matches(":focus-visible")) { enter(); wave(i, true); active(i); } });
    c.addEventListener("keydown", (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; const n = e.key === "Home" ? 0 : e.key === "End" ? 10 : d ? clamp(0, 10, i + d) : -1; if (n >= 0) { e.preventDefault(); cs[n].tabIndex = 0; cs[n].focus(); enter(); wave(n, true); active(n); } });
  });
  row.addEventListener("focusout", (e) => { if (!row.contains(e.relatedTarget)) rest(); });
  const init = () => { label(cur, 0); phs.forEach((p, k) => p.classList.toggle("is-on", k === PH(cur))); };
  init(); addEventListener("resize", init);
  if (slide) {
    const sync = () => { const f = clamp(0, 10, (box.scrollLeft / Math.max(1, box.scrollWidth - box.clientWidth)) * 10); enter(); wave(f, true); active(Math.round(f)); };
    box.addEventListener("scroll", sync, { passive: true }); sync();
  }
}

/* 5.2 · D02: o cartão sob o cursor cresce e se endireita */
function social() {
  const l = $(".d2-l");
  if (!l) return;
  const hs = $$("[data-d2]", l), set = (i) => { l.classList.toggle("is-live", i >= 0); hs.forEach((h, k) => h.classList.toggle("is-on", k === i)); };
  hs.forEach((h, i) => {
    if (hover) h.addEventListener("mouseenter", () => set(i));
    h.addEventListener("focus", () => { if (h.matches(":focus-visible")) set(i); });
  });
  l.addEventListener("mouseleave", () => set(-1)); l.addEventListener("focusout", (e) => { if (!l.contains(e.relatedTarget)) set(-1); });
  if (hover) hs.forEach((h) => h.addEventListener("mouseleave", (e) => { if (!e.relatedTarget || !e.relatedTarget.closest || !e.relatedTarget.closest("[data-d2]")) set(-1); }));
}

/* 5.3 · Mês a mês */
function month() {
  const sec = $("[data-mes]");
  if (!sec) return;
  const pubs = $$("[data-pub]", sec), bars = $$("[data-bar]", sec), on = $("[data-cal-on]", sec), nums = $$("[data-m-num] span", sec);
  const W = $("[data-m-w]", sec), S = $("[data-m-s]", sec), O = $("[data-m-o]", sec), F = $("[data-m-f]", sec), live = $("[data-m-live]", sec), prev = $("[data-m-prev]", sec), next = $("[data-m-next]", sec);
  let cur = 6, front = 0, wait = 0;
  const ring = () => { const c = pubs[cur], st = getComputedStyle(c), w = c.offsetWidth; on.style.transform = `translate(${+st.getPropertyValue("--c") * w}px, ${+st.getPropertyValue("--r") * w}px)`; };
  const go = (i, say) => {
    if (i === cur || i < 0 || i >= pubs.length) return;
    const dir = i > cur ? 1 : -1, d = pubs[i].dataset;
    pubs[cur].classList.remove("is-on"); pubs[cur].removeAttribute("aria-current"); bars[cur].classList.remove("is-on");
    cur = i; pubs[i].classList.add("is-on"); pubs[i].setAttribute("aria-current", "date"); bars[i].classList.add("is-on"); ring();
    W.textContent = d.w; S.textContent = d.s; O.textContent = String(i + 1).padStart(2, "0"); F.textContent = d.f;
    prev.disabled = i === 0; next.disabled = i === pubs.length - 1;
    const out = nums[front], inn = nums[(front = 1 - front)];
    gsap.killTweensOf(nums); inn.textContent = d.n;
    if (reduced) { gsap.set(out, { opacity: 0 }); gsap.set(inn, { opacity: 1, y: 0 }); }
    else { gsap.to(out, { y: -16 * dir, opacity: 0, duration: .25, ease: "std" }); gsap.fromTo(inn, { y: 16 * dir, opacity: 0 }, { y: 0, opacity: 1, duration: .25, ease: "std" }); }
    if (say) live.textContent = `Dia ${d.n}, ${d.w}, ${d.f}`;
  };
  gsap.set(nums[1], { opacity: 0 }); ring(); addEventListener("resize", ring);
  const soon = (i) => { clearTimeout(wait); wait = setTimeout(() => go(i), 45); }; // mouse rápido: só o último dia
  pubs.forEach((p, i) => { if (hover) p.addEventListener("mouseenter", () => soon(i)); p.addEventListener("click", () => { clearTimeout(wait); go(i, true); }); p.addEventListener("focus", () => { if (p.matches(":focus-visible")) go(i, true); }); });
  bars.forEach((b, i) => { if (hover) b.addEventListener("mouseenter", () => soon(i)); });
  prev.addEventListener("click", () => go(cur - 1, true)); next.addEventListener("click", () => go(cur + 1, true));
}

// Os pins vêm antes dos demais gatilhos, para as posições seguintes já contarem com o espaço deles.
export function metodoPins() { brandingBook(); siteWindow(); arc(); }
export function metodoAnims() { loops(); pulse(); avatar(); identity(); channels(); social(); month(); }
