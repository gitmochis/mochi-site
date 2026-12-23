// Interações das páginas de etapa (Despertar e Revelação), conforme a especificação de comportamento.
import { gsap } from "gsap";

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

// links internos de rolagem ("Explorar o Despertar", "Explorar a estratégia")
function scrollLinks() {
  $$("[data-scroll-to]").forEach((a) => a.addEventListener("click", (e) => {
    const t = $(a.getAttribute("href"));
    if (!t) return;
    e.preventDefault();
    window.__lenis ? window.__lenis.scrollTo(t, { offset: -24, immediate: reduced }) : t.scrollIntoView({ behavior: reduced ? "auto" : "smooth" });
  }));
}

/* ---------- Revelação · B01: pilares ---------- */
function pillars() {
  const sec = $("[data-pillars]");
  if (!sec) return;
  const pils = $$("[data-pil]", sec), box = $("[data-pil-detail]", sec), fade = $("[data-pil-fade]", sec);
  const [k, t, d] = [".rv-dk", ".rv-dt", ".rv-dd"].map((s) => $(s, fade));
  // altura fixa = maior conteúdo, para não haver saltos
  const fit = () => {
    const keep = [k.textContent, t.textContent, d.textContent];
    let h = 0;
    pils.forEach((p) => { k.textContent = p.dataset.k; t.textContent = p.dataset.t; d.textContent = p.dataset.d; h = Math.max(h, box.offsetHeight); });
    [k.textContent, t.textContent, d.textContent] = keep;
    box.style.minHeight = `${h}px`;
  };
  document.fonts.ready.then(fit); addEventListener("resize", () => { box.style.minHeight = ""; fit(); });
  let cur = 0, timer;
  const go = (i, focus) => {
    if (i === cur) return;
    cur = i;
    pils.forEach((p, n) => { const on = n === i; p.classList.toggle("is-on", on); p.setAttribute("aria-selected", String(on)); p.tabIndex = on ? 0 : -1; });
    if (focus) pils[i].focus();
    const p = pils[i];
    const swap = () => { k.textContent = p.dataset.k; t.textContent = p.dataset.t; d.textContent = p.dataset.d; fade.classList.remove("is-fade"); };
    clearTimeout(timer);
    if (reduced) return swap();
    fade.classList.add("is-fade"); timer = setTimeout(swap, 200);
  };
  pils.forEach((p, i) => {
    p.addEventListener("click", () => go(i));
    p.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowRight") { e.preventDefault(); go((cur + 1) % pils.length, true); }
      if (e.key === "ArrowUp" || e.key === "ArrowLeft") { e.preventDefault(); go((cur - 1 + pils.length) % pils.length, true); }
    });
  });
}

/* ---------- Revelação · B02: moodboards empilhados ---------- */
function moodboards() {
  const stack = $("[data-mb-stack]");
  if (!stack) return;
  const cards = $$("[data-mb]", stack), tabsEl = $$("[data-mb-tab]"), cap = $("[data-mb-cap]");
  const N = cards.length;
  // pilha do Figma: frente 502×287; meio 470×269 (35 px acima); fundo 438×250 (70 px acima)
  const SLOT = [{ s: 1, y: 0, z: 3 }, { s: 470 / 502, y: -35 / 502, z: 2 }, { s: 438 / 502, y: -70 / 502, z: 1 }];
  let cur = 1, busy = false;
  const order = (c) => { const mid = c + 1 < N ? c + 1 : c - 1; return [c, mid, [0, 1, 2].find((x) => x !== c && x !== mid)]; };
  const layout = (instant) => {
    const w = stack.offsetWidth;
    order(cur).forEach((idx, slot) => {
      const S = SLOT[slot];
      gsap.set(cards[idx], { zIndex: S.z });
      gsap.to(cards[idx], { scale: S.s, y: S.y * w, duration: instant || reduced ? 0 : .45, ease: "power3.out", overwrite: true });
    });
  };
  const go = (i) => {
    if (i < 0 || i >= N || i === cur || busy) return false;
    cur = i; busy = true;
    tabsEl.forEach((t, k) => { const on = k === i; t.classList.toggle("is-on", on); t.setAttribute("aria-selected", String(on)); });
    stack.setAttribute("aria-label", `Moodboard ${tabsEl[i].textContent} — role sobre a área, deslize ou use as setas`);
    layout();
    setTimeout(() => { busy = false; }, reduced ? 0 : 450);
    return true;
  };
  layout(true);
  addEventListener("resize", () => layout(true));
  tabsEl.forEach((t, i) => t.addEventListener("click", () => go(i)));
  // teclado (componente em foco)
  stack.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight" || e.key === "ArrowDown") { if (cur < N - 1) { e.preventDefault(); go(cur + 1); } }
    if (e.key === "ArrowLeft" || e.key === "ArrowUp") { if (cur > 0) { e.preventDefault(); go(cur - 1); } }
  });
  // roda do mouse / trackpad: uma intenção = um moodboard; nas pontas a rolagem segue para a página
  stack.setAttribute("data-lenis-prevent-wheel", "");
  let acc = 0, idleT = null, locked = false;
  stack.addEventListener("wheel", (e) => {
    const dy = e.deltaMode === 1 ? e.deltaY * 16 : e.deltaMode === 2 ? e.deltaY * innerHeight : e.deltaY;
    const dir = Math.sign(dy);
    const atEdge = (dir < 0 && cur === 0) || (dir > 0 && cur === N - 1);
    if (atEdge && !locked) { // deixa a página rolar
      acc = 0;
      if (window.__lenis) { e.preventDefault(); window.__lenis.scrollTo(window.__lenis.animatedScroll + dy, { immediate: true }); }
      return;
    }
    e.preventDefault();
    clearTimeout(idleT); idleT = setTimeout(() => { locked = false; acc = 0; }, 220); // fim do gesto
    if (locked || busy) return;
    acc += dy;
    if (Math.abs(acc) >= 40) { locked = true; acc = 0; go(cur + (dir > 0 ? 1 : -1)); }
  }, { passive: false });
  // toque: deslize horizontal (sem bloquear a rolagem vertical: touch-action pan-y)
  let sx = null, sy = 0;
  stack.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse") { sx = e.clientX; sy = e.clientY; } });
  stack.addEventListener("pointerup", (e) => {
    if (sx === null) return;
    const dx = e.clientX - sx, dy = e.clientY - sy; sx = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(cur + (dx < 0 ? 1 : -1));
  });
  stack.addEventListener("pointercancel", () => { sx = null; });
  void cap; // legenda única do Figma para os três caminhos
}

export function etapas() {
  scrollLinks();
  pillars();
  moodboards();
}
