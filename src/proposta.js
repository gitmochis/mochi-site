// Configurador da proposta (05 → 06.A–D/X → 08) e candidatura (07). Estados e diálogos do frame 09.
// Tudo roda no navegador: a composição fica no localStorage deste visitante; nada é enviado a servidor.
import { gsap } from "gsap";
import { propostaPDF } from "./proposta-pdf.js";

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const KEY = "mb-proposta";
const store = {
  get() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } },
  set(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch { return false; } },
};

export function proposta() {
  const root = $("[data-proposta]");
  const order = ["planos", "a", "b", "c", "d", "x", "resumo"];
  const live = $("[data-live]");
  const DB = JSON.parse($("[data-planos]").textContent), TK = Object.keys(DB.terms);
  let st = Object.assign({ sel: [], fields: {}, money: true, view: "planos", plan: "pro", term: "anual" }, store.get());
  if (st.v !== 2) { st.sel = []; st.v = 2; } // os códigos do catálogo antigo têm outro significado
  // vindo dos planos da Home: /proposta/?plano=basic&prazo=anual
  const q = new URLSearchParams(location.search);
  if (DB.plans[q.get("plano")]) { st.plan = q.get("plano"); st.view = "planos"; if (DB.terms[q.get("prazo")]) st.term = q.get("prazo"); }
  if (!DB.plans[st.plan]) st.plan = "pro";
  if (!DB.terms[st.term]) st.term = "anual";
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const dirty = () => $$("[data-sum-state]").forEach((p) => (p.innerHTML = "Rascunho não salvo<br>Alterações não publicadas"));
  const persist = () => store.set({ ...st, saved: undefined });

  // seleção de serviços
  const items = $$("[data-srv]");
  items.forEach((it) => {
    const code = it.dataset.srv;
    if (!it.classList.contains("is-req") && st.sel.includes(code)) setOn(it, true);
    $(".psrv__row", it).addEventListener("click", () => {
      if (it.classList.contains("is-req")) return;
      const on = !it.classList.contains("is-on");
      setOn(it, on);
      st.sel = on ? [...new Set([...st.sel, code])] : st.sel.filter((c) => c !== code);
      persist(); dirty(); totals();
      live.textContent = `${code} ${on ? "adicionado" : "removido"}.`;
    });
  });
  function setOn(it, on) {
    it.classList.toggle("is-on", on);
    $(".psrv__row", it).setAttribute("aria-pressed", String(on));
    $(".psrv__i", it).textContent = on ? "✓" : "+";
  }
  function chosen() {
    const seen = new Set();
    return items.filter((it) => it.classList.contains("is-on") && !seen.has(it.dataset.srv) && seen.add(it.dataset.srv));
  }
  // resumo final: itens escolhidos ficam marcados; os que estão fora dos planos entram na lista própria
  function totals() {
    const ch = chosen(), codes = ch.map((i) => i.dataset.srv);
    $$("[data-res-srv]").forEach((r) => r.classList.toggle("is-on", codes.includes(r.dataset.resSrv)));
    const out = ch.filter((i) => "out" in i.dataset);
    $("[data-res-out]").innerHTML = out.length ? out.map((i) => `<div class="pres__r is-on"><span class="pres__c">${i.dataset.srv}</span><span>${$(".psrv__n", i).textContent}</span><span class="pres__i">${$(".psrv__p", i).textContent}</span></div>`).join("") : `<p class="pres__empty">Nenhum item selecionado.</p>`;
  }

  // celular: barra com o plano atual, que leva ao resumo da etapa
  const bar = Object.assign(document.createElement("button"), { type: "button", className: "pbar-m" });
  bar.innerHTML = "<span style='margin:0'><b></b><span>Ver resumo e investimento</span></span><i aria-hidden='true'>↓</i>";
  document.body.appendChild(bar);
  const sumBox = () => $(".pview.is-on [data-psum]", root);
  const barText = () => { $("b", bar).textContent = `Plano ${DB.plans[st.plan].n} · ${st.money ? `${price()}/mês` : "Sob consulta"}`; };
  const barShow = () => { const b = sumBox(), r = b && b.getBoundingClientRect(); bar.classList.toggle("is-on", Boolean(b) && innerWidth < 768 && r.top > innerHeight - 80); };
  bar.addEventListener("click", () => window.__lenis?.scrollTo(sumBox(), { offset: -65, immediate: reduced }));
  addEventListener("scroll", barShow, { passive: true }); addEventListener("resize", barShow);

  // plano e prazo: todos os resumos (A–D, X e final) mostram a mesma escolha
  const price = () => DB.plans[st.plan].v[TK.indexOf(st.term)];
  let swapT;
  function paint() {
    barText();
    const p = DB.plans[st.plan], t = DB.terms[st.term];
    $$("[data-sum-plan]").forEach((e) => (e.textContent = `PLANO ${p.n.toUpperCase()} · MENSALIDADE`));
    $$("[data-sum-price]").forEach((e) => { e.textContent = st.money ? price() : "Sob consulta"; e.nextElementSibling.hidden = !st.money; });
    $$("[data-sum-cond], [data-plan-cond]").forEach((e) => (e.textContent = t.c));
    $$("[data-sum-phrase]").forEach((e) => (e.innerHTML = p.f));
    $$("[data-sum-items]").forEach((e) => (e.innerHTML = p.i.map((x) => `<li>${x}</li>`).join("")));
    $$("[data-plan-price]").forEach((e) => (e.textContent = st.money ? `${DB.plans[e.dataset.planPrice].v[TK.indexOf(st.term)]}/mês` : "Sob consulta"));
  }
  function choose(k, v, say = true) {
    if (st[k] === v && say) return;
    st[k] = v; persist();
    $$(`[data-${k}-opt]`).forEach((b) => { const on = b.dataset[`${k}Opt`] === v; b.classList.toggle("is-on", on); b.setAttribute("aria-checked", String(on)); b.tabIndex = on ? 0 : -1; });
    $$(".pplan").forEach((p) => p.classList.toggle("is-on", p.dataset.plan === st.plan));
    clearTimeout(swapT);
    const boxes = $$("[data-sum-swap]");
    if (!say || reduced) { boxes.forEach((b) => b.classList.remove("is-swap")); paint(); }
    else { boxes.forEach((b) => b.classList.add("is-swap")); swapT = setTimeout(() => { paint(); boxes.forEach((b) => b.classList.remove("is-swap")); }, 100); }
    if (say) { dirty(); live.textContent = `Plano ${DB.plans[st.plan].n}, ${DB.terms[st.term].n}: ${price()} por mês.`; }
  }
  ["plan", "term"].forEach((k) => $$(`[data-${k}-opt]`).forEach((b) => {
    b.addEventListener("click", () => choose(k, b.dataset[`${k}Opt`]));
    b.addEventListener("keydown", (e) => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!d) return;
      e.preventDefault(); const all = [...b.parentElement.children], n = all[(all.indexOf(b) + d + all.length) % all.length];
      choose(k, n.dataset[`${k}Opt`]); n.focus();
    });
  }));
  choose("plan", st.plan, false); choose("term", st.term, false);

  // navegação entre etapas
  function go(v, focus = true) {
    if (!order.includes(v)) v = "planos";
    const cur = $(".pview.is-on", root), next = $(`[data-view="${v}"]`, root);
    if (cur !== next) {
      cur?.classList.remove("is-on"); next.classList.add("is-on");
      if (!reduced) gsap.fromTo(next.children, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .8, stagger: .06, ease: "reveal" });
    }
    st.view = v; persist(); requestAnimationFrame(barShow);
    history.replaceState(null, "", `${location.pathname}#${v}`);
    $("[data-prev]").hidden = v === "planos";
    $("[data-pdf-flow]").hidden = v !== "resumo";
    $("[data-next] .pill__t").textContent = v === "resumo" ? "SALVAR PROPOSTA" : v === "x" ? "VER RESUMO →" : "PRÓXIMO →";
    if (focus) { window.__lenis?.scrollTo(root.offsetTop - 0, { immediate: reduced }); $("h1", next)?.setAttribute("tabindex", "-1"); $("h1", next)?.focus({ preventScroll: true }); }
  }
  $$("[data-go]").forEach((b) => b.addEventListener("click", () => go(b.dataset.go)));
  $("[data-prev]").addEventListener("click", () => go(order[order.indexOf(st.view) - 1]));
  $("[data-next]").addEventListener("click", () => st.view === "resumo" ? save() : go(order[order.indexOf(st.view) + 1]));
  $$("[data-choose]").forEach((b) => b.addEventListener("click", () => { choose("plan", b.dataset.choose); go("a"); }));

  // mostrar / ocultar investimento (09 · Valores ocultos)
  const tg = $("[data-toggle-money]");
  const money = () => {
    tg.setAttribute("aria-pressed", String(st.money)); $("span", tg).textContent = st.money ? "◉" : "◯";
    paint();
  };
  tg.addEventListener("click", () => { st.money = !st.money; persist(); money(); });
  money();

  // campos (dados rápidos e completos)
  $$("[data-store]").forEach((f) => {
    if (st.fields[f.name]) f.value = st.fields[f.name];
    f.addEventListener("input", () => { st.fields[f.name] = f.value; persist(); dirty(); });
  });
  const cnpj = $('input[name="cnpj"]');
  cnpj.addEventListener("input", () => {
    const d = cnpj.value.replace(/\D/g, "").slice(0, 14);
    cnpj.value = d.replace(/^(\d{2})(\d)/, "$1.$2").replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3").replace(/\.(\d{3})(\d)/, ".$1/$2").replace(/(\d{4})(\d)/, "$1-$2");
  });

  // diálogos
  const dlg = (n) => $(`[data-dlg="${n}"]`);
  const open = (n) => { $$("dialog[open]").forEach((d) => d.close()); dlg(n).showModal(); };
  $$("[data-open]").forEach((b) => b.addEventListener("click", () => open(b.dataset.open)));
  $$("[data-close]").forEach((b) => b.addEventListener("click", () => b.closest("dialog").close()));
  $$("dialog").forEach((d) => d.addEventListener("click", (e) => { if (e.target === d) d.close(); }));
  function save() {
    const data = { ...st, savedAt: new Date().toISOString() };
    if (!store.set(data)) return open("falha");
    $$("[data-sum-state]").forEach((p) => (p.innerHTML = `Versão salva neste navegador<br>${new Date().toLocaleString("pt-BR")}`));
    open("salva");
  }
  $$("[data-save]").forEach((b) => b.addEventListener("click", save));
  $("[data-copy]").addEventListener("click", async () => {
    const url = `${location.origin}${location.pathname}#resumo`;
    try { await navigator.clipboard.writeText(url); open("copiado"); } catch { open("falha"); }
  });

  // PDF da proposta (08 · resumo)
  $$("[data-pdf]").forEach((b) => b.addEventListener("click", async () => {
    const line = (r) => ({ code: r.querySelector(".pres__c").textContent, name: r.children[1].textContent, inc: r.querySelector(".pres__i").textContent, on: r.classList.contains("is-on") });
    const stages = $$("[data-res-stage]").map((g) => ({ title: $("h2", g).textContent, sub: $("p", g).textContent, items: $$(".pres__r", g).map(line) }));
    const p = DB.plans[st.plan], t = DB.terms[st.term];
    b.setAttribute("aria-busy", "true");
    try {
      await propostaPDF({ fields: st.fields, stages, out: $$("[data-res-out] .pres__r").map(line), intro: $(".pres__in").textContent, note: $(".pres__note").textContent,
        plan: { name: p.n, term: t.n, cond: t.c, price: st.money ? `${price()}/mês` : "Sob consulta", phrase: p.f.replace(/<br>/g, " "), items: p.i } });
      live.textContent = "PDF da proposta gerado.";
    } catch (e) { console.error(e); open("falha"); }
    b.removeAttribute("aria-busy");
  }));

  totals();
  go(location.hash.slice(1) || st.view, false);
}

export function contato() {
  const f = $("[data-cand]"), err = $("[data-err]", f);
  f.addEventListener("submit", (e) => {
    e.preventDefault();
    const bad = [...f.elements].filter((el) => el.willValidate && !el.checkValidity());
    $$(".pfield", f).forEach((l) => l.classList.toggle("is-bad", bad.includes($("input,textarea", l))));
    if (bad.length) { err.textContent = "Confira os campos destacados."; bad[0].focus(); return; }
    err.textContent = "";
    // Sem destino configurado: a candidatura não é enviada a lugar nenhum ainda.
    $('[data-dlg="recebida"]').showModal();
  });
}
