// Trilha sonora sem botão: tenta tocar assim que a página abre. Se o navegador bloquear
// (regra de Chrome e Safari), entra no primeiro toque, clique ou tecla em qualquer lugar.
// A volta é feita na amostra exata (Web Audio), sem pausa.
const SRC = "/media/trilha-satori.mp3";
const START = .25, LEN = 75.44245;   // sobra .25 s de cada lado do trecho repetido (tools/trilha_loop.py)
const FIRST = .5, VOL = .32, KEY = "mb-som";
const GESTURES = ["pointerup", "touchend", "click", "keydown"];

const AC = window.AudioContext || window.webkitAudioContext;
let ctx, gain, buffer, src, startedAt = 0, offset = FIRST;

try { const t = JSON.parse(sessionStorage.getItem(KEY))?.t; if (t >= START && t < START + LEN) offset = t; } catch { /* começa do início */ }
const save = () => {
  if (!src) return;
  const t = START + ((offset - START + ctx.currentTime - startedAt) % LEN);
  try { sessionStorage.setItem(KEY, JSON.stringify({ t })); } catch { /* sem armazenamento: só não lembra */ }
};

// só começa quando o arquivo está pronto e o navegador liberou o som
function start() {
  if (src || !buffer || ctx.state !== "running") return;
  src = ctx.createBufferSource();
  Object.assign(src, { buffer, loop: true, loopStart: START, loopEnd: START + LEN });
  src.connect(gain); startedAt = ctx.currentTime; src.start(0, offset);
  gain.gain.setValueAtTime(0, startedAt); gain.gain.linearRampToValueAtTime(VOL, startedAt + 2.5);
}
const wake = () => { if (!document.hidden) ctx.resume().catch(() => {}); };

if (AC) {
  ctx = new AC();
  gain = ctx.createGain(); gain.gain.value = 0; gain.connect(ctx.destination);
  ctx.addEventListener("statechange", () => {
    if (ctx.state !== "running") return;
    GESTURES.forEach((e) => removeEventListener(e, wake, true));
    start();
  });
  GESTURES.forEach((e) => addEventListener(e, wake, true));
  wake();
  fetch(SRC).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })
    .then((b) => new Promise((ok, no) => ctx.decodeAudioData(b, ok, no)))
    .then((b) => { buffer = b; start(); })
    .catch(() => {});                // sem a trilha, o site segue normal

  // outra aba ou tela bloqueada: pausa; ao voltar, continua
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) { save(); ctx.suspend(); }
    else { GESTURES.forEach((e) => addEventListener(e, wake, true)); wake(); }
  });
  addEventListener("pagehide", save);
  addEventListener("pageshow", (e) => { if (e.persisted) wake(); });
}
