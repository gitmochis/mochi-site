// Trilha sonora: começa em silêncio e só toca depois do clique (regra dos navegadores).
// O arquivo é baixado no primeiro clique. A volta é feita na amostra exata (Web Audio), sem pausa.
import "./som.css";

const SRC = "/media/trilha-satori.mp3";
const START = .25, LEN = 75.44245;   // sobra .25 s de cada lado do trecho repetido (tools/trilha_loop.py)
const FIRST = .5, VOL = .32, KEY = "mb-som";

let ctx, gain, buffer, src, startedAt = 0, offset = FIRST, on = false, waiting = false, busy = null;

const read = () => { try { return JSON.parse(sessionStorage.getItem(KEY)); } catch { return null; } };
const pos = () => (src ? START + ((offset - START + ctx.currentTime - startedAt) % LEN) : offset);
const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify({ on, t: pos() })); } catch { /* sem armazenamento: só não lembra */ } };

const btn = Object.assign(document.createElement("button"), { type: "button", className: "som" });
btn.innerHTML = '<span class="som__bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="som__t">SOM</span>';
const paint = () => {
  btn.classList.toggle("is-on", on && !waiting);
  btn.setAttribute("aria-pressed", String(on));
  btn.setAttribute("aria-label", on ? "Desligar a trilha sonora" : "Ligar a trilha sonora");
};

function fade(to, s) {
  const g = gain.gain, t = ctx.currentTime;
  g.cancelScheduledValues(t); g.setValueAtTime(g.value, t); g.linearRampToValueAtTime(to, t + s);
}
function context() {
  if (ctx) return;
  ctx = new (window.AudioContext || window.webkitAudioContext)();
  gain = ctx.createGain(); gain.gain.value = 0; gain.connect(ctx.destination);
}
async function load() {
  if (buffer) return;
  busy ??= fetch(SRC).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then((b) => ctx.decodeAudioData(b)).then((b) => { buffer = b; });
  try { await busy; } finally { busy = null; }
}
async function play() {
  context();
  ctx.resume();                      // dentro do gesto, exigido no iPhone
  await load();
  if (!on) return;
  if (!src) {
    src = ctx.createBufferSource();
    Object.assign(src, { buffer, loop: true, loopStart: START, loopEnd: START + LEN });
    src.connect(gain); startedAt = ctx.currentTime; src.start(0, offset);
  }
  fade(VOL, 2.5);
}
let stopping;
async function set(v) {
  on = v; waiting = false; clearTimeout(stopping); paint();
  try {
    if (on) await play();
    else if (ctx) { fade(0, .6); stopping = setTimeout(() => ctx.suspend(), 700); }
  } catch { on = false; paint(); }
  save();
}

btn.addEventListener("click", () => set(waiting ? true : !on));
document.body.appendChild(btn);

// outra aba ou tela bloqueada: pausa; ao voltar, continua
document.addEventListener("visibilitychange", () => {
  if (!ctx || !on) return;
  if (document.hidden) { save(); ctx.suspend(); } else ctx.resume();
});
addEventListener("pagehide", save);

// veio de outra página do site com o som ligado: continua do mesmo ponto
const last = read();
if (last?.on) {
  on = true; offset = last.t >= START && last.t < START + LEN ? last.t : FIRST;
  context();
  waiting = true; paint();
  const go = () => { if (!waiting) return; waiting = false; removeEventListener("pointerup", first, true); removeEventListener("keydown", first, true); set(true); };
  // se o navegador exigir um novo gesto, o primeiro toque ou tecla na página retoma
  const first = (e) => { if (!btn.contains(e.target)) go(); };
  addEventListener("pointerup", first, true); addEventListener("keydown", first, true);
  if (ctx.state === "running") go(); else ctx.addEventListener("statechange", () => ctx.state === "running" && go());
  ctx.resume().catch(() => {});
} else paint();
