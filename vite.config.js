import { defineConfig } from "vite";
import { createHash } from "node:crypto";
import { globSync, readFileSync } from "node:fs";
import { resolve } from "node:path";

// site com várias páginas: cada index.html (Home, /cases/, /cases/<slug>/ …) é uma entrada
const pages = globSync("**/index.html", { exclude: (p) => /node_modules|dist|\.reanimate/.test(p) });

// O CSS de celular precisa ser o último: na montagem, o Vite junta os estilos comuns e troca a ordem.
// Por isso ele fica em public/ e o link é recolocado no fim do <head> depois que os outros entram.
const mobileLast = {
  name: "mobile-css-last",
  apply: "build",
  transformIndexHtml: {
    order: "post",
    handler(html, { path }) {
      const re = /\s*<link rel="stylesheet"[^>]*href="\/mobile\.css"[^>]*>/;
      if (!re.test(html)) throw new Error(`${path}: falta o link de /mobile.css`);
      const v = createHash("sha1").update(readFileSync(resolve("public/mobile.css"))).digest("hex").slice(0, 8);
      return html.replace(re, "").replace("</head>", `  <link rel="stylesheet" href="/mobile.css?v=${v}">\n</head>`);
    },
  },
};

export default defineConfig({
  plugins: [mobileLast],
  build: {
    rollupOptions: { input: Object.fromEntries(pages.map((p) => [p.replace(/\/?index\.html$/, "") || "home", resolve(p)])) },
  },
});
