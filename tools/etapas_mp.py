# Conteúdo das páginas Manifestação (Figma 798:5493) e Permanência (816:5561). Usado por build_etapas.py.

# ---------------- MANIFESTAÇÃO ----------------
CIRC = ['Publicação', 'E-book', 'Planilha', 'Aula', 'Prompt', 'Agente de IA', 'Blog', 'Aplicativos', 'Contato', 'Treinamento', 'Lançamento']
circ_html = ''.join(f'<button class="c4{" is-on" if i == 10 else ""}" type="button" role="option" aria-selected="{"true" if i == 10 else "false"}" tabindex="{0 if i == 10 else -1}" style="--i:{i}" data-c4="{i}"><span class="c4-l">{n}</span><span class="c4-c">{i + 1:02d}</span></button>' for i, n in enumerate(CIRC))
manifestacao = f'''    <section class="mp-hero" aria-labelledby="mn-title"><p>03 / MANIFESTAÇÃO</p><h1 id="mn-title">Ganhar o mundo.</h1><p class="mp-sub">Desenvolvimento da estrutura digital da marca.</p></section>
    <section class="c2" aria-labelledby="c02-t">
      <p class="mp-k">C02 / SITE E ECOSSISTEMA DIGITAL</p><h2 class="c2-t" id="c02-t">Sua marca.<br>Conectada ao mundo.</h2><p class="c2-p">Desenvolvimento da estrutura digital da marca.</p>
      <div class="c2-win" data-c2><img class="c2-b" src="/media/man-plataforma.webp" alt="Plataforma Chronos: visão geral da operação" data-c2-back /><img class="c2-f" src="/media/man-site.webp" alt="Site institucional da Chronos" data-c2-front /></div>
    </section>
    <section class="c4s" aria-labelledby="c04-t">
      <p class="mp-k">C04 / CANAIS E LANÇAMENTO</p><h2 class="c2-t" id="c04-t">Canais e lançamento.</h2><p class="c4-p">Preparação dos pontos de contato e lançamento da marca.</p>
      <div class="c4-scroll" data-c4-scroll><div class="c4-area" data-c4-area>
        <span class="c4-line" data-c4-line aria-hidden="true"></span>
        <p class="c4-tag" data-c4-tag aria-live="polite"><span data-c4-text>Projeto no ar</span></p>
        <div class="c4-row" role="listbox" aria-label="Canais e lançamento, de 01 Publicação a 11 Lançamento" aria-orientation="horizontal">{circ_html}</div>
        <div class="c4-bar"><span class="c4-base"></span><p class="c4-ph is-a" data-ph="0"><span>Atrai</span></p><p class="c4-ph is-b" data-ph="1"><span>Converte</span></p><p class="c4-ph is-c" data-ph="2"><span>Colocar no ar</span></p></div>
        <span class="c4-dot" data-c4-dot aria-hidden="true"><i></i></span>
      </div></div>
      <p class="c4-tx">Estruturamos o <b>blog e os aplicativos</b>, criamos <b>iscas digitais</b> como e-books, planilhas, aulas, prompts ou agentes de IA, <b>treinamos a equipe</b> para ter autonomia e <b>colocamos o projeto no ar</b> nos canais definidos com o cliente.</p>
    </section>'''

# ---------------- PERMANÊNCIA ----------------
APP = {'inicio': ('Início', 'Conteúdos criados<br>com o DNA da marca'), 'ritmo': ('Ritmo', 'Quantidade e dias<br>definidos por você'), 'revisar': ('Revisar', 'Revisa, edita e aprova<br>pelo celular')}
ORD = ['ritmo', 'revisar', 'inicio', 'ritmo', 'revisar', 'inicio', 'ritmo']
arc = ''.join(f'<figure class="d1-c" data-d1="{i}"{"" if 2 <= i <= 4 else " aria-hidden=true"}><span class="d1-card"><img src="/media/per-app-{k}.webp" alt="{"App Meu Mochi, tela " + APP[k][0] if 2 <= i <= 4 else ""}" /></span><figcaption><small>{APP[k][0]}</small>{APP[k][1]}</figcaption></figure>' for i, k in enumerate(ORD))
days = ''.join(f'<span class="d1-day{" is-on" if on else ""}">{d}</span>' for d, on in [('S', 1), ('T', 0), ('Q', 1), ('Q', 0), ('S', 1), ('S', 1), ('D', 0)])
CS = [('storytelling', '01', 'Storytelling', -2.5, 155), ('conexao', '02', 'Conexão', 0, 563), ('autoridade', '03', 'Autoridade', 2.5, 971)]
cs_html = ''.join(f'<li class="d2-hit" tabindex="0" style="--x:{x};--r:{r}deg" data-d2="{i}"><div class="d2-card"><img src="/media/per-{k}.webp" alt="Exemplo de conteúdo: {t}" loading="lazy" /><p class="d2-leg"><span>{n}</span><b>{t}</b><small>Linha de conteúdo</small></p></div></li>' for i, (k, n, t, r, x) in enumerate(CS))
CAN = ['Instagram', 'Facebook', 'TikTok', 'LinkedIn', 'YouTube', 'Mensagens privadas']

PUB = [(3, 'Terça', 'Primeira semana', 'Reels'), (5, 'Quinta', 'Primeira semana', 'Carrossel'), (8, 'Domingo', 'Segunda semana', 'Blog'), (10, 'Terça', 'Segunda semana', 'Reels'), (12, 'Quinta', 'Segunda semana', 'Anúncio'),
       (15, 'Domingo', 'Terceira semana', 'Live'), (17, 'Terça', 'Terceira semana', 'Reels'), (19, 'Quinta', 'Terceira semana', 'Carrossel'), (22, 'Domingo', 'Quarta semana', 'Blog'), (24, 'Terça', 'Quarta semana', 'Reels'), (26, 'Quinta', 'Quarta semana', 'Anúncio')]
P = {d[0]: (i, *d[1:]) for i, d in enumerate(PUB)}
DARK = {12, 15, 26}
def day(n):
    c, r = (n - 1) % 7, (n - 1) // 7
    pos = f'--c:{c};--r:{r}'
    if n not in P: return f'<span class="cal-d" style="{pos}">{n}</span>'
    i, w, s, f = P[n]
    return f'<button type="button" class="cal-d is-pub{" is-dark" if n in DARK else ""}{" is-on" if n == 17 else ""}" style="{pos}" data-pub="{i}" data-n="{n}" data-w="{w}" data-s="{s}" data-f="{f}" aria-label="Dia {n}, {w}: {f}"{" aria-current=date" if n == 17 else ""}>{n}</button>'
cal = ''.join(f'<span class="cal-h" style="--c:{i}">{d}</span>' for i, d in enumerate('DSTQQSS')) + ''.join(day(n) for n in range(1, 32))
bars = ''.join(f'<i class="{"is-pub" if n in P else ""}{" is-on" if n == 17 else ""}"{f" data-bar={P[n][0]}" if n in P else ""}></i>' for n in range(1, 32))

ARW = lambda d: f'<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="{d}" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def ring(size):  # anel com 4 marcas (fixo) + anel pontilhado (gira)
    return f'<svg class="rg" viewBox="0 0 156 156" fill="none" stroke="#d6d6d4" aria-hidden="true"><circle cx="78" cy="78" r="77.5"/><path d="M78 0v10M78 146v10M0 78h10M146 78h10"/><circle class="rg-dot" cx="78" cy="78" r="62" stroke-dasharray="1.6 5.09" stroke-linecap="round" stroke-width="1.3"/></svg>'
K, RED = '#171714', '#f42237'
dot = lambda x, y, r, c=K: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
IC = {
 'planejamento': (60, 64, f'<g stroke="{K}" stroke-width="1.6"><rect y="6" width="60" height="58" rx="7"/><path d="M0 21h60M16 0v11M44 0v11"/></g>' + ''.join(dot(11 + 12.6 * c, 31 + 11 * r, 2.2, RED if (r, c) == (1, 2) else K) for r in range(3) for c in range(4))),
 'roteiros': (50, 68, f'<g stroke="{K}" stroke-width="1.6"><path d="M0 0h36l14 14v54H0V0Z"/><path d="M36 0v14h14M10 26h30M10 36h24M10 56h18"/></g><path d="M10 46h30" stroke="{RED}" stroke-width="1.8"/>'),
 'canais': (79.2, 90, f'<g stroke="{K}" stroke-width="1.6"><path d="M39.6 5v80M5 25l69.2 40M74.2 25 5 65"/></g>' + ''.join(dot(x, y, 5) for x, y in [(39.6, 5), (74.2, 25), (74.2, 65), (39.6, 85), (5, 65), (5, 25)]) + dot(39.6, 45, 11, RED)),
 'ajustes': (60, 48, f'<path d="M0 6h60M0 24h60M0 42h60" stroke="{K}" stroke-width="1.6"/>' + dot(18, 6, 6) + dot(44, 24, 7, RED) + dot(26, 42, 6)),
 'blog': (63.75, 52.5, f'<g stroke="{K}" stroke-width="1.5"><rect width="63.75" height="52.5" rx="6.56"/><path d="M0 12.2h63.75M30 22.5h24.4M30 31.9h24.4M30 41.2h15"/></g><rect x="9.4" y="21.6" width="13.1" height="19.7" rx="1.9" fill="{RED}"/>'),
 'comunidade': (65.6, 61.9, f'<path d="M32.8 4.7 60.9 27.2 49.7 57.2H15.9L4.7 27.2Zm0 0v28.1M60.9 27.2 32.8 32.8M49.7 57.2 32.8 32.8 15.9 57.2M4.7 27.2l28.1 5.6" stroke="{K}" stroke-width="1.5"/>' + ''.join(dot(x, y, 4.7) for x, y in [(32.8, 4.7), (60.9, 27.2), (49.7, 57.2), (15.9, 57.2), (4.7, 27.2)]) + dot(32.8, 32.8, 7.5, RED)),
 'meta': (73, 59.4, f'<g stroke="{K}" stroke-width="1.76"><path d="M0 19.8h15.4L50.6 0v57.2L15.4 37.4H0V19.8Z"/><path d="m8.8 37.4 6.6 22h11L19.8 40.7"/></g><path d="M59.4 17.6c4.4 6.6 4.4 15.4 0 22M67.1 9.9c7.7 11 7.7 26.4 0 37.4" stroke="{RED}" stroke-width="1.98"/>'),
 'google': (69.3, 69.3, f'<g stroke="{K}" stroke-width="1.76"><circle cx="27.5" cy="27.5" r="27.5"/><path d="m47.3 47.3 22 22M16.5 38.5v-8.8"/><path d="M27.5 38.5v-11"/></g><path d="M38.5 38.5V20" stroke="{RED}" stroke-width="1.76"/>'),
 'ciclo': (132, 132, f'<g stroke="{K}" stroke-width="2.2"><path d="M81.95 10.45a57.75 57.75 0 0 1 39.6 39.6"/><path d="m125.67 37.95-4.13 12.1-10.72-5.09"/><path d="M121.55 81.95a57.75 57.75 0 0 1-39.6 39.6"/><path d="m94.05 125.67-12.1-4.13 5.08-10.72"/><path d="M50.05 121.55a57.75 57.75 0 0 1-39.6-39.6"/><path d="m6.32 94.05 4.13-12.1 10.72 5.08"/></g><g stroke="{RED}" stroke-width="2.475"><path d="M10.45 50.05a57.75 57.75 0 0 1 39.6-39.6"/><path d="m37.95 6.32 12.1 4.13-5.09 10.72"/></g>' + dot(66, 8.25, 8.25, RED) + dot(123.75, 66, 8.25) + dot(66, 123.75, 8.25) + dot(8.25, 66, 8.25)),
}
def icon(k, cls=''):
    w, h, body = IC[k]
    return f'<svg class="ic {cls}" viewBox="-1.5 -1.5 {w + 3} {h + 3}" style="--w:{w + 3};--h:{h + 3}" fill="none" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{body}</svg>'
CY = [('planejamento', 'Planejamento', 'Prioridades, pautas e calendário'), ('roteiros', 'Roteiros', 'Das pautas aos roteiros'), ('canais', 'Canais', 'Canais, blog e comunidade'), ('ajustes', 'Ajustes', 'Pelos resultados do mês')]
cy_html = ''.join(f'<li class="cy" data-spin-card><div class="cy-in"><b>{t}</b><span class="cy-r">{ring(156)}{icon(k)}</span><small>{d}</small></div></li>' for k, t, d in CY)
SV = [('blog', 'D04', 'Blog', 'is-s', 98, 1330), ('meta', 'D05', 'Meta Ads', 'is-m', 322, 1302), ('google', 'D06', 'Google Ads', 'is-m', 858, 1302), ('comunidade', 'D07', 'Comunidade', 'is-s', 1122, 1330)]
sv = lambda k, c, t, cls, x, y: f'<li class="sv {cls}" tabindex="0" style="--x:{x};--y:{y - 1265}"><div class="sv-in"><small>{c}</small><b>{t}</b><span class="sv-r">{ring(146)}{icon(k)}</span></div></li>'
sv_html = ''.join(sv(*x) for x in SV) + f'<li class="sv is-l" tabindex="0" style="--x:563;--y:0" data-spin-card><div class="sv-in"><b>Serviços do mês</b><span class="sv-r">{ring(214)}{icon("ciclo", "is-cycle")}</span><small>Conforme os serviços<br>contratados</small></div></li>'

INSTA = '<svg viewBox="0 0 36 36" fill="none" stroke="#fff" stroke-width="3.2" aria-hidden="true"><rect x="1.6" y="1.6" width="32.8" height="32.8" rx="9.4"/><circle cx="18" cy="18" r="7.6"/><circle cx="27.6" cy="8.4" r="2.15" fill="#fff" stroke="none"/></svg>'
permanencia = f'''    <section class="mp-hero is-per" aria-labelledby="pm-title"><p>04 / PERMANÊNCIA</p><h1 id="pm-title">Atravessar o tempo.</h1><p class="mp-sub">Conteúdo e acompanhamento para manter a marca em movimento.</p></section>
    <section class="d1" aria-labelledby="d01-t">
      <p class="mp-k is-c">D01 / FREQUÊNCIA E CADÊNCIA</p><h2 class="d1-t" id="d01-t">Frequência e<br>cadência.</h2><p class="d1-p">Planejamento contínuo da presença digital.</p>
      <div class="d1-pin" data-d1-pin><div class="d1-stage" data-d1-stage>{arc}</div></div>
      <div class="d1-days" role="img" aria-label="Dias de publicação: segunda, quarta, sexta e sábado">{days}</div>
      <p class="d1-w">4 conteúdos por semana</p><p class="d1-ws">Revisa, edita e aprova pelo celular.</p>
      <div class="d1-tx"><p>Nossa plataforma, o Meu Mochi, usa o DNA digital da marca para criar conteúdos com IA.</p><p>O cliente define quantos conteúdos quer por semana e em quais dias, revisa, edita ou pede ajustes pelo celular e aprova o que vai ao ar.</p></div>
    </section>
    <section class="d2" aria-labelledby="d02-t">
      <span class="d2-ic">{INSTA}</span><p class="mp-k is-c">D02 / GESTÃO DE CANAIS SOCIAIS</p>
      <h2 class="d2-t" id="d02-t">Gestão de canais sociais.<br><span>Um papel para cada canal.</span></h2><p class="d2-p">Criação, produção e distribuição de conteúdos estáticos, carrosséis, vídeos, motions e roteiros.</p>
      <ul class="d2-can">{''.join(f'<li>{c}</li>' for c in CAN)}</ul>
      <ul class="d2-l">{cs_html}</ul>
      <p class="d2-n">Adaptamos a produção, a publicação e as interações ao papel de cada canal contratado.</p>
    </section>
    <section class="mm" aria-labelledby="mm-t" data-mes>
      <p class="mp-k is-c">D01 A D07 / MÊS A MÊS</p><h2 class="d2-t is-mm" id="mm-t">Mês a mês.</h2><p class="mm-p">Definimos prioridades, pautas e calendário, transformamos as pautas em roteiros e cuidamos dos canais, do blog, dos anúncios e da comunidade, ajustando tudo pelos resultados.</p>
      <div class="mm-panel">
        <div class="mm-day"><p class="mm-w" data-m-w>Terça</p><p class="mm-s" data-m-s>Terceira semana</p><p class="mm-o">Publicação <span data-m-o>07</span> de 11</p>
          <p class="mm-num" aria-hidden="true" data-m-num><span>17</span><span></span></p><p class="mm-f" data-m-f>Reels</p>
          <div class="cal"><span class="cal-on" data-cal-on aria-hidden="true"></span>{cal}</div>
          <div class="mm-bars" aria-hidden="true">{bars}</div><p class="mm-c1">Calendário do mês</p><p class="mm-c2">11 publicações</p>
          <div class="mm-ar"><button type="button" aria-label="Publicação anterior" data-m-prev>{ARW('M17 10H3M9 4l-6 6 6 6')}</button><button type="button" aria-label="Próxima publicação" data-m-next>{ARW('M3 10h14M11 4l6 6-6 6')}</button></div>
          <p class="sr-only" aria-live="polite" data-m-live></p></div>
        <ul class="cy-l">{cy_html}</ul>
      </div>
      <ul class="sv-l" aria-label="Serviços do mês">{sv_html}</ul>
    </section>'''
