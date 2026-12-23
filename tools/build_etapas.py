# Gera /metodo/despertar/ (Figma 355:7128 · 02 / Despertar) e /metodo/revelacao/ (Figma 703:5274 · 03 / Revelação).
# Uso: python3 tools/build_etapas.py
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import head, header, FOOTER, ROOT

ARR = '<svg width="16" height="16" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5" stroke="currentColor" stroke-width="1.5"/></svg>'
def pill(label, href, dark=False, attrs=''):
    return f'<a class="epill{" is-dark" if dark else ""}" href="{href}" {attrs}><span>{label}</span>{ARR}</a>'
ETAPAS = [('despertar', 'Despertar'), ('revelacao', 'Revelação'), ('manifestacao', 'Manifestação'), ('permanencia', 'Permanência')]
def mtabs(cur):
    return '<nav class="mtabs" aria-label="Etapas do Método Satori">' + ''.join(f'<a class="mtab{" is-on" if k == cur else ""}" href="/metodo/{k}/"{" aria-current=page" if k == cur else ""}>{n}</a>' for k, n in ETAPAS) + '</nav>'
def page(title, desc, body, key):
    return f'''{head(title, desc).replace('  <link rel="stylesheet" href="/src/mobile.css" />', '  <link rel="stylesheet" href="/src/metodo.css" />' + chr(10) + '  <link rel="stylesheet" href="/src/mobile.css" />')}
<body data-page="{key}">
  <a class="skip" href="#conteudo">Pular para o conteúdo</a>
  <main id="conteudo" data-main>
    <div class="pbar">{header('light', current='metodo')}</div>
    {mtabs(key)}
{body}
  </main>
{FOOTER}
  <script type="module" src="/src/pages.js"></script>
</body>
</html>
'''

# ---------------- DESPERTAR ----------------
AV = '<span class="dp-av"><img src="/media/desp-int-1.webp" alt="" /><img src="/media/desp-int-2.webp" alt="" /><img src="/media/desp-int-3.webp" alt="" /></span>'
tabs = [('01', 'Diagnóstico', 'k-ink'), ('02', 'Arquitetura dos dados', 'k-brand'), ('03', 'Agente da marca', 'k-brand')]
tab_html = ''.join(f'<button class="dp-tab {c}{" is-on" if i == 0 else ""}" role="tab" type="button" id="dpt-{i}" aria-controls="dpp-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" data-dp-tab="{i}"><span>{n}</span>{t}</button>' for i, (n, t, c) in enumerate(tabs))
panes = [
 f'''<div class="dp-main"><h3 class="dp-h">Sua história é o ponto de partida.</h3>
      <div class="dp-photos"><img src="/media/desp-int-1.webp" alt="Entrevista de diagnóstico com o fundador" /><img src="/media/desp-int-2.webp" alt="Reunião de diagnóstico" /><img src="/media/desp-int-3-v2.webp" alt="Sato, a agente de entrevista da Mochi" /></div>
      <p class="dp-cap">Entrevista — Sato</p><p class="dp-sub">Escuta guiada para conhecer a marca, seu público e seus objetivos.</p></div>
    <aside class="dp-side"><p class="dp-k">01 / DIAGNÓSTICO</p><p class="dp-st">Escutar antes<br>de traçar a <em>rota.</em></p><p class="dp-sp">A entrevista revela a história e o momento da marca. O histórico e o relatório transformam a conversa em uma base de decisão.</p>
      <ul class="dp-steps"><li>1.1&nbsp; Entrevista — Sato</li><li>1.2&nbsp; Histórico da reunião</li><li>1.3&nbsp; Relatório do diagnóstico</li></ul></aside>''',
 f'''<div class="dp-main"><h3 class="dp-h">Da conversa à informação organizada.</h3>
      <div class="dp-arq"><div class="dp-mini"><span>Entrevista</span><span>Histórico da reunião</span><span>Relatório do diagnóstico</span></div>
      <div class="dp-card"><p class="dp-k is-brand">KATA / ORGANIZAÇÃO</p><p class="dp-ct">Um contexto claro.<br>Uma base em comum.</p><p class="dp-cp">História, público, objetivos e informações da marca reunidos e estruturados.</p><p class="dp-cl">2.1&nbsp; Estruturar os dados — Kata</p></div></div></div>
    <aside class="dp-side"><p class="dp-k is-brand">02 / ARQUITETURA DOS DADOS</p><p class="dp-st">Organizar para<br>enxergar melhor.</p><p class="dp-sp">Estruturamos o que foi descoberto para que as informações façam sentido juntas e sustentem as próximas etapas.</p>
      <ul class="dp-steps"><li>2.1&nbsp; Estruturar os dados — Kata</li></ul></aside>''',
 f'''<div class="dp-main"><h3 class="dp-h">O conhecimento da marca ganha uma base.</h3>
      <div class="dp-card is-wide"><p class="dp-ag"><span class="dp-m">M</span>Agente da marca</p><p class="dp-ct">Uma memória para a sua marca.</p><p class="dp-cp">O diagnóstico e os dados estruturados formam o contexto de referência do agente.</p>
      <div class="dp-chips"><span>História</span><span>Público</span><span>Objetivos</span></div></div></div>
    <aside class="dp-side"><p class="dp-k is-brand">03 / AGENTE DA MARCA</p><p class="dp-st">O contexto fica.<br>A marca avança.</p><p class="dp-sp">Criamos o agente da marca a partir da base organizada no Despertar, reunindo o conhecimento que vai orientar a continuidade.</p>
      <ul class="dp-steps"><li>3.&nbsp; Criar o agente da marca</li></ul></aside>''']
pane_html = ''.join(f'<div class="dp-pane{" is-on" if i == 0 else ""}" role="tabpanel" id="dpp-{i}" aria-labelledby="dpt-{i}" data-dp-pane="{i}"{"" if i == 0 else " hidden"}>{p}</div>' for i, p in enumerate(panes))
cols = [('01', 'Diagnóstico', 'Conhecer o momento da marca.', ['Entrevista — Sato', 'Histórico da reunião', 'Relatório do diagnóstico']),
        ('02', 'Arquitetura dos dados', 'Transformar informação em uma base clara.', ['Estruturar os dados — Kata']),
        ('03', 'Agente da marca', 'Reunir o contexto para dar continuidade.', ['Criar o agente da marca'])]
cols_html = ''.join(f'<div class="ds-col" data-batch><p class="ds-n">{n}</p><h3 class="ds-t">{t}</h3><p class="ds-d">{d}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for n, t, d, li in cols)
win = lambda k, items, tag: f'<div class="dw"><p class="dw-bar"><i></i><i></i><i></i>{k}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul><p class="dw-tag">{tag}</p></div>'
cards3 = [(win('Sato / Coleta', ['Entrevista', 'Materiais', 'Pesquisa'], 'Sato coleta'), 'Organização do<br>conhecimento', 'Entrevistas, materiais e pesquisas reunidos em uma base clara e acessível.'),
          (win('Kata / Organização', ['História da marca', 'Público', 'Objetivos'], 'DNA digital estruturado'), 'Construção do<br>DNA digital', 'A Kata organiza o contexto da marca para orientar estratégia e conteúdo.'),
          (win('Agente da marca', ['Contexto da marca', 'Estratégia', 'Conteúdo'], 'Contexto pronto para consulta'), 'Estruturação do<br>agente da marca', 'O agente é estruturado a partir desse conhecimento, preservando o contexto da marca.')]
cards3_html = ''.join(f'<article class="dc" data-batch>{w}<h4>{t}</h4><p>{p}</p></article>' for w, t, p in cards3)
flow_l = ''.join(f'<span class="fl-p is-l" style="top:calc({y} * var(--u))">{t}</span>' for t, y in [('Entrevista', 0), ('Materiais', 110), ('Pesquisa', 220)])
flow_r = ''.join(f'<span class="fl-p is-r" style="top:calc({y} * var(--u))">{t}</span>' for t, y in [('Estratégia', 0), ('Conteúdo', 110), ('Agente da marca', 220)])
despertar = f'''    <section class="ep-hero" aria-labelledby="dp-title">
      <div class="ep-top"><p>01 / DESPERTAR</p><p>MÉTODO SATORI</p></div>
      <h1 class="ep-h1" id="dp-title" data-split-lines>Encontre o norte.<br>Antes de <em>avançar.</em></h1>
      <p class="ep-lead" data-split-descr>Entrevista e diagnóstico: compreensão da história, dos desafios, do mercado e das oportunidades da empresa.</p>
      <div class="ep-ctas" data-batch>{pill('Explorar o Despertar', '#painel', True, 'data-scroll-to')}{pill('Voltar à jornada', '/#metodo')}</div>
    </section>
    <section class="dp-panel" id="painel" aria-label="Prévia da jornada do Despertar" data-dp>
      <div class="dp-head"><p>MOCHI.BROTHERS / DESPERTAR</p><span></span><p class="dp-prev">PRÉVIA DA JORNADA</p></div>
      <div class="dp-panes"><div class="dp-pane is-on">{panes[0]}</div></div>
    </section>
    <section class="dna" aria-label="DNA digital">
      <div class="dna-orb"><span class="dna-hit" data-loop><span class="dna-glow"></span><img src="/media/desp-orb-v2.webp" alt="" /></span>
        <div class="dna-tip is-l" data-batch><b>Sato coleta</b><span>Entrevista, materiais e pesquisa.</span></div>
        <div class="dna-tip is-r" data-batch><b>DNA digital</b><span>Conhecimento organizado para orientar a marca.</span></div></div>
      <p class="ep-k is-c is-brand" data-batch>A02 / DESPERTAR · ARQUITETURA DE DADOS</p>
      <h2 class="ds-h is-48" data-split-lines>A informação se organiza.<br>A marca ganha <em>direção.</em></h2>
      <p class="ep-lead is-18" data-split-descr>Organizamos o conhecimento, construímos o DNA digital e estruturamos o agente da marca.</p>
      <p class="ep-k is-c is-brand is-10" data-batch>FLUXO DO DNA DIGITAL</p>
      <h3 class="ds-h is-38" data-split-lines>Do conhecimento<br>à direção.</h3>
      <div class="flow" data-batch><span class="fl-k is-l">Sato coleta</span><span class="fl-k is-r">DNA digital orienta</span>
        <svg class="fl-lines" viewBox="0 0 900 270" fill="none" aria-hidden="true"><path d="M164 25 C 300 25, 290 135, 384 135 M164 135 H384 M164 245 C 300 245, 290 135, 384 135 M516 135 C 610 135, 600 25, 736 25 M516 135 H736 M516 135 C 610 135, 600 245, 736 245" stroke="#d8d7d2" stroke-width="1.2"/></svg>
        {flow_l}<div class="fl-c"><b>DNA<br>digital</b><span>Kata organiza</span></div>{flow_r}</div>
      <div class="dcs">{cards3_html}</div>
    </section>
    <nav class="stabs" aria-label="Seções"><a class="pill pill--paper" href="/metodo/"><span class="pill__t">O método</span></a><a class="pill pill--paper" href="/cases/"><span class="pill__t">Cases</span></a><a class="pill pill--paper" href="/proposta/"><span class="pill__t">Sua proposta</span></a></nav>'''

# ---------------- REVELAÇÃO ----------------
PIL = [('Propósito', 'O sentido da marca.', '01 / PROPÓSITO', 'O motivo que dá sentido à marca.', 'Definimos o que a marca acredita, por que existe e que futuro quer construir.'),
       ('Posicionamento', 'O espaço que ela ocupa.', '02 / POSICIONAMENTO', 'Um lugar claro na mente do público.', 'Determinamos como a marca quer ser reconhecida e qual espaço deseja ocupar no mercado.'),
       ('Público', 'As pessoas com quem fala.', '03 / PÚBLICO', 'Clareza sobre com quem a marca fala.', 'Identificamos quem a marca quer alcançar, o que essas pessoas valorizam e como se conectar com elas.'),
       ('Diferenciação', 'O que a torna própria.', '04 / DIFERENCIAÇÃO', 'O que torna a marca uma escolha própria.', 'Encontramos os atributos e as escolhas que a distinguem de outras opções do mercado.'),
       ('Proposta de valor', 'Por que escolher a marca.', '05 / PROPOSTA DE VALOR', 'Por que escolher a sua marca.', 'Traduzimos os diferenciais em benefícios claros para que o público entenda o valor da marca.')]
pil_html = ''.join(f'<button class="rv-pil{" is-on" if i == 0 else ""}" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" style="top:calc({70 + 126 * i} * var(--u))" data-pil="{i}" data-k="{k}" data-t="{t}" data-d="{d}"><b>{n}</b><span>{s}</span><i>{i + 1:02d}</i></button>' for i, (n, s, k, t, d) in enumerate(PIL))
ctx = ''.join(f'<div class="rv-ctx" style="top:calc({y} * var(--u))"><p class="rv-cn">{n}</p><p class="rv-ct">{t}</p><p class="rv-cd">{d}</p></div>' for n, t, d, y in [('01', 'Mercado', 'O cenário em que a marca atua.', 102), ('02', 'Concorrência', 'As alternativas com que a marca é comparada.', 357), ('03', 'Público', 'As pessoas para quem o valor precisa fazer sentido.', 612)])
MOODS = [('01', 'Conservadora', '/media/rev-mood-1.webp'), ('02', 'Sugerida', '/media/rev-mood-2.webp'), ('03', 'Disruptiva', '/media/rev-mood-3.webp')]
mood_imgs = ''.join(f'<img class="mb-card" src="{src}" alt="Moodboard {n} · {t}" data-mb="{i}" draggable="false" />' for i, (n, t, src) in enumerate(MOODS))
mood_tabs = ''.join(f'<button class="mb-tab{" is-on" if i == 1 else ""}" type="button" role="tab" aria-selected="{"true" if i == 1 else "false"}" data-mb-tab="{i}">{n} · {t}</button>' for i, (n, t, _) in enumerate(MOODS))
B03 = [('LINGUAGEM / IDENTIDADE VERBAL', 'Uma voz própria.<br>Uma marca reconhecível.', 'Construímos a linguagem que traduz a estratégia em palavras e aproxima a marca das pessoas.', 'Voz da marca · Tom de comunicação · Linguagem e mensagens'),
       ('EXPRESSÃO / IDENTIDADE VISUAL', 'Uma expressão própria.<br>A essência em cada detalhe.', 'Transformamos a estratégia em um sistema visual que torna a marca consistente e reconhecível.', 'Símbolos e logotipo · Cores e tipografia · Sistema visual e aplicações')]
idt = ''.join(f'<div class="id-pane{" is-on" if i == 0 else ""}" data-id-pane="{i}"{"" if i == 0 else " hidden"}><h3 class="id-h">{h}</h3><div><p class="id-p">{p}</p><p class="id-c">{c}</p></div></div>' for i, (_, h, p, c) in enumerate(B03))
import re as _re
_sv = open(os.path.join(ROOT, 'public/media/rev-ticks.svg'), encoding='utf-8').read()
_t = _re.findall(r'<path d="(M[^"Z]+)" stroke-width', _sv)
_t.sort(key=lambda d: float(_re.findall(r'[\d.]+', d)[1]))
TICKS = '<svg class="rv-ticks" viewBox="0 0 265 526" fill="none" aria-hidden="true" data-loop>' + ''.join(f'<path d="{d}" stroke="#D3263C" stroke-width="4" stroke-linecap="round" style="animation-delay:{i / len(_t) * 4:.2f}s"/>' for i, d in enumerate(_t)) + '</svg>'
BB = [('cores', 'Cores da marca', 45, 440, 663, 290), ('tipografia', 'Tipografia', 10, 450, 663, 490), ('protecao', 'Área de proteção', 10, 500, 663, 1015), ('arquitetura', 'Arquitetura dos produtos', -10, 500, 663, 1645), ('construcao', 'Construção da marca', 10, 500, 663, 2275)]
bb_html = ''.join(f'<span class="bb-pg" data-bb="{i}" style="--r:{r};--w:{w}"><img src="/media/rev-bb-{k}.webp" alt="{t}" /></span>' for i, (k, t, r, w, _, _) in enumerate(BB))
FD = [('elon', 'Elon Musk', 'Tesla', 155, 606), ('alfredo', 'Alfredo Soares', 'G4', 455, 536), ('adib', 'João Adib', 'CIMED', 755, 606), ('vini', 'Vini Moura', 'Virtux · Mochi', 1055, 536)]
fd_html = ''.join(f'<li class="fd" tabindex="0" style="--x:{x - 72};--y:{y - 64}"><span class="fd-ph"><img src="/media/fd-{k}.webp" alt="Retrato de {n}" loading="lazy" /></span><b>{n}</b><span class="fd-co">{c}</span></li>' for k, n, c, x, y in FD)
revelacao = f'''    <section class="ep-hero is-rev" aria-labelledby="rv-title">
      <p class="ep-k is-c is-brand" data-batch>02 / REVELAÇÃO</p>
      <h1 class="ep-h1 is-66" id="rv-title" data-split-lines>Revelar o valor.</h1>
      <p class="ep-lead is-21" data-split-descr>Construção estratégica da marca e de sua diferenciação.</p>
      <div class="ep-ctas" data-batch>{pill('Explorar a estratégia', '#b01', True, 'data-scroll-to')}{pill('Voltar à jornada', '/#metodo')}</div>
    </section>
    <section class="rv" id="b01" aria-labelledby="b01-k" data-pillars>
      <div class="rv-top"><p class="is-brand" id="b01-k">B01 / ESTRATÉGIA DE MARCA</p><p>SELECIONE UM PILAR PARA EXPLORAR</p></div>
      <div class="rv-comp">
        {ctx}
        <img class="rv-arc" src="/media/rev-arc.svg" alt="" aria-hidden="true" />
        <span class="rv-pulse" data-pulse data-loop aria-hidden="true"><span class="rv-orb"></span><span class="rv-glow"></span></span>
        {TICKS}
        <p class="rv-core"><b>Marca</b><span>VALOR &amp; DIREÇÃO</span></p>
        <div class="rv-pils" role="tablist" aria-label="Pilares da estratégia">{pil_html}</div>
      </div>
      <div class="rv-det" aria-live="polite" data-pil-detail><div data-pil-fade><p class="rv-dk">01 / PROPÓSITO</p><p class="rv-dt">O motivo que dá sentido à marca.</p><p class="rv-dd">Definimos o que a marca acredita, por que existe e que futuro quer construir.</p></div></div>
      <h2 class="rv-sum" data-split-lines>Uma marca clara por dentro.<br>Um valor reconhecível por fora.</h2>
      <p class="rv-sum-s" data-batch>Propósito · Posicionamento · Público · Diferenciação · Proposta de valor</p>
    </section>
    <section class="mb" aria-labelledby="b02-t">
      <div class="mb-box">
        <p class="ep-k is-c is-brand">B02 / DIREÇÃO CRIATIVA</p>
        <h2 class="mb-h" id="b02-t" data-split-lines>Três caminhos. Um universo <em>criativo.</em></h2>
        <p class="mb-p" data-batch>Pesquisa de referências, moodboards e definição do universo criativo.</p>
        <div class="mb-stack" tabindex="0" role="group" aria-roledescription="carrossel" aria-label="Moodboards — role sobre a área, deslize ou use as setas" data-mb-stack>{mood_imgs}</div>
        <div class="mb-tabs" role="tablist" aria-label="Moodboards">{mood_tabs}</div>
        <p class="mb-cap" aria-live="polite" data-mb-cap>Um caminho para explorar novas possibilidades de expressão.</p>
      </div>
    </section>
    <section class="id" aria-labelledby="b03-k" data-id>
      <p class="ep-k is-c is-brand" id="b03-k">B03 / IDENTIDADE VERBAL E VISUAL</p>
      <div class="id-tabs" role="tablist"><button class="id-tab is-on" type="button" role="tab" aria-selected="true" data-id-tab="0">Identidade verbal</button><button class="id-tab" type="button" role="tab" aria-selected="false" data-id-tab="1">Identidade visual</button></div>
      <div class="id-panes">{idt}</div>
      <div class="id-top"><p>APLICAÇÕES DA MARCA</p><p>Arraste para o lado para explorar</p></div>
      <div class="id-rail" tabindex="0" aria-label="Aplicações da marca — arraste ou use as setas" data-rail>
        <div class="id-track" data-rail-track>
          <figure class="id-slide"><figcaption>01 / LINGUAGEM DA MARCA</figcaption><img src="/media/rev-app-1.webp" alt="Peças de linguagem da marca" draggable="false" /></figure>
          <figure class="id-slide"><figcaption>02 / EXPRESSÃO VISUAL</figcaption><img src="/media/rev-app-2.webp" alt="Expressão visual aplicada em fachada" draggable="false" /></figure>
        </div>
      </div>
    </section>
    <section class="bb" aria-labelledby="b04-t">
      <div class="bb-vis" data-bb-vis><p class="bb-k">B04 / BRANDING BOOK</p>
        <p class="bb-big">ESTRATÉGIA E IDENTIDADE.<br>UMA DIREÇÃO PARA APLICAR.</p>{bb_html}</div>
      <div class="bb-tx"><div><h2 class="bb-t" id="b04-t">Branding Book</h2><p class="bb-s">A marca, documentada.</p></div><p class="bb-d">Documentação da estratégia, identidade e diretrizes de aplicação.</p></div>
      <div class="bb-cols"><div><p>01 / ESTRATÉGIA</p><p>Propósito, posicionamento e proposta de valor.</p></div><div><p>02 / IDENTIDADE</p><p>Linguagem, logotipo, cores e tipografia.</p></div><div><p>03 / APLICAÇÃO</p><p>Diretrizes para manter a marca consistente em cada ponto de contato.</p></div></div>
    </section>
    <section class="av" aria-labelledby="b05-t" data-avatar>
      <p class="av-k">B05 / AVATAR</p><p class="av-k2">MOCHI / PERSONA DIGITAL</p>
      <div class="av-face"><img src="/media/avatar-frontal-hd.webp" alt="Avatar digital da marca, de frente" /><video muted playsinline preload="metadata" tabindex="-1" aria-hidden="true" data-avatar-video><source src="/media/avatar-mochi-hd.mp4" type="video/mp4" /><source src="/media/avatar-mochi-hd.webm" type="video/webm" /></video></div>
      <h2 class="av-t" id="b05-t">Avatar &amp;<br>Expressão</h2><p class="av-p">Uma presença reconhecível<br>para a sua marca.</p>
      <dl class="av-l"><div><dt>Aparência</dt><dd>Visual e estilo</dd></div><div><dt>Personalidade</dt><dd>Traços e atitude</dd></div><div><dt>Voz da marca</dt><dd>Como fala e escreve</dd></div></dl>
      <p class="av-f">Presença</p><p class="av-fp">Função nos conteúdos<br>e pontos de contato.</p>
      <p class="av-h">Mova o cursor para explorar o avatar</p>
    </section>
    <section class="fl" aria-labelledby="b06-t">
      <p class="fl-k0">B06 / FOUNDER LED GROWTH</p><h2 class="fl-t" id="b06-t">Founder Led<br>Growth</h2><p class="fl-d">Construção do posicionamento e da autoridade do fundador.</p>
      <ul class="fd-l">{fd_html}</ul>
      <p class="fl-n">A estratégia pode envolver o fundador, o avatar ou ambos.</p>
    </section>
    <nav class="ep-nav" aria-label="Navegação entre etapas">{pill('Voltar ao Despertar', '/metodo/despertar/')}{pill('Ver todas as etapas', '/#metodo')}</nav>'''

from etapas_mp import manifestacao, permanencia
for path, html_ in [('metodo/despertar', page('Despertar · Método Satori · Mochi Brothers', 'Despertar: entrevista e diagnóstico para encontrar o norte da marca.', despertar, 'despertar')),
                    ('metodo/revelacao', page('Revelação · Método Satori · Mochi Brothers', 'Revelação: construção estratégica da marca e de sua diferenciação.', revelacao, 'revelacao')),
                    ('metodo/manifestacao', page('Manifestação · Método Satori · Mochi Brothers', 'Manifestação: desenvolvimento da estrutura digital da marca.', manifestacao, 'manifestacao')),
                    ('metodo/permanencia', page('Permanência · Método Satori · Mochi Brothers', 'Permanência: conteúdo e acompanhamento para manter a marca em movimento.', permanencia, 'permanencia'))]:
    d = os.path.join(ROOT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html_)
print('ok etapas')
