# Aplica a revisão de 23/12 em build_etapas.py (Despertar enxuto, Revelação B04–B06, abas do método).
p='tools/build_etapas.py'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b,n)
# página: CSS das etapas + abas do método no topo
rep("def page(title, desc, body, key):\n    return f'''{head(title, desc)}", '''ETAPAS = [('despertar', 'Despertar'), ('revelacao', 'Revelação'), ('manifestacao', 'Manifestação'), ('permanencia', 'Permanência')]
def mtabs(cur):
    return '<nav class="mtabs" aria-label="Etapas do Método Satori">' + ''.join(f'<a class="mtab{" is-on" if k == cur else ""}" href="/metodo/{k}/"{" aria-current=page" if k == cur else ""}>{n}</a>' for k, n in ETAPAS) + '</nav>'
def page(title, desc, body, key):
    return f\'\'\'{head(title, desc).replace('</head>', '  <link rel="stylesheet" href="/src/metodo.css" />' + chr(10) + '</head>')}''')
rep("<div class=\"pbar\">{header('light', current='metodo')}</div>\n{body}","<div class=\"pbar\">{header('light', current='metodo')}</div>\n    {mtabs(key)}\n{body}")
s=s.replace("{pill('Voltar à jornada', '/')}","{pill('Voltar à jornada', '/#metodo')}").replace("{pill('Ver todas as etapas', '/')}","{pill('Ver todas as etapas', '/#metodo')}")
# Despertar: sem barra de abas interna, sem "O que acontece"
rep("/media/desp-int-3.webp\" alt=\"Sato","/media/desp-int-3-v2.webp\" alt=\"Sato")
rep("<p>MOCHI.BROTHERS / DESPERTAR</p>{AV}<p class","<p>MOCHI.BROTHERS / DESPERTAR</p><span></span><p class")
rep('''      <div class="dp-tabs" role="tablist" aria-label="Etapas do Despertar">{tab_html}</div>
      <div class="dp-panes">{pane_html}</div>''','''      <div class="dp-panes"><div class="dp-pane is-on">{panes[0]}</div></div>''')
a=s.index('    <section class="ds" aria-labelledby="ds-t">'); b=s.index('    <section class="dna" aria-label="DNA digital">')
s=s[:a]+s[b:]
rep('<div class="dna-orb"><img src="/media/desp-orb.webp" alt="" />','<div class="dna-orb"><span class="dna-hit" data-loop><span class="dna-glow"></span><img src="/media/desp-orb-v2.webp" alt="" /></span>')
rep('''      <div class="dcs">{cards3_html}</div>
    </section>\'\'\'''','''      <div class="dcs">{cards3_html}</div>
    </section>
    <nav class="stabs" aria-label="Seções"><a class="pill pill--paper" href="/metodo/"><span class="pill__t">O método</span></a><a class="pill pill--paper" href="/cases/"><span class="pill__t">Cases</span></a><a class="pill pill--paper" href="/proposta/"><span class="pill__t">Sua proposta</span></a></nav>\'\'\'''')
# Revelação: esfera viva + traços em sequência
rep('''<span class="rv-orb" aria-hidden="true"></span><span class="rv-glow" aria-hidden="true"></span>
        <img class="rv-ticks" src="/media/rev-ticks.svg" alt="" aria-hidden="true" />''','''<span class="rv-pulse" data-pulse data-loop aria-hidden="true"><span class="rv-orb"></span><span class="rv-glow"></span></span>
        {TICKS}''')
rep("revelacao = f'''",'''import re as _re
_sv = open(os.path.join(ROOT, 'public/media/rev-ticks.svg'), encoding='utf-8').read()
_t = _re.findall(r'<path d="(M[\\d.\\- ]+L[\\d.\\- ]+)" stroke-width', _sv) or _re.findall(r'<path d="(M[^"Z]+)" stroke-width', _sv)
_t.sort(key=lambda d: float(_re.findall(r'[\\d.]+', d)[1]))
TICKS = '<svg class="rv-ticks" viewBox="0 0 265 526" fill="none" aria-hidden="true" data-loop>' + ''.join(f'<path d="{d}" stroke="#D3263C" stroke-width="4" stroke-linecap="round" style="animation-delay:{i / len(_t) * 4:.2f}s"/>' for i, d in enumerate(_t)) + '</svg>'
BB = [('cores', 'Cores da marca', 45, 440, 663, 290), ('tipografia', 'Tipografia', 10, 450, 663, 490), ('protecao', 'Área de proteção', 10, 500, 663, 1015), ('arquitetura', 'Arquitetura dos produtos', -10, 500, 663, 1645), ('construcao', 'Construção da marca', 10, 500, 663, 2275)]
bb_html = ''.join(f'<img class="bb-pg" src="/media/rev-bb-{k}.webp" alt="{t}" data-bb="{i}" style="--r:{r};--w:{w}" />' for i, (k, t, r, w, _, _) in enumerate(BB))
FD = [('elon', 'Elon Musk', 'Tesla', 155, 606), ('alfredo', 'Alfredo Soares', 'G4', 455, 536), ('adib', 'João Adib', 'CIMED', 755, 606), ('vini', 'Vini Moura', 'Virtux · Mochi', 1055, 536)]
fd_html = ''.join(f'<li class="fd" tabindex="0" style="--x:{x - 72};--y:{y - 64}"><span class="fd-ph"><img src="/media/fd-{k}.webp" alt="Retrato de {n}" loading="lazy" /></span><b>{n}</b><span class="fd-co">{c}</span></li>' for k, n, c, x, y in FD)
revelacao = f\'\'\'''')
rep('''    <nav class="ep-nav" aria-label="Navegação entre etapas">''','''    <section class="bb" aria-labelledby="b04-t">
      <div class="bb-vis" data-bb-vis><p class="bb-k">B04 / BRANDING BOOK</p>
        <p class="bb-big">ESTRATÉGIA E IDENTIDADE.<br>UMA DIREÇÃO PARA APLICAR.</p>{bb_html}</div>
      <div class="bb-tx"><div><h2 class="bb-t" id="b04-t">Branding Book</h2><p class="bb-s">A marca, documentada.</p></div><p class="bb-d">Documentação da estratégia, identidade e diretrizes de aplicação.</p></div>
      <div class="bb-cols"><div><p>01 / ESTRATÉGIA</p><p>Propósito, posicionamento e proposta de valor.</p></div><div><p>02 / IDENTIDADE</p><p>Linguagem, logotipo, cores e tipografia.</p></div><div><p>03 / APLICAÇÃO</p><p>Diretrizes para manter a marca consistente em cada ponto de contato.</p></div></div>
    </section>
    <section class="av" aria-labelledby="b05-t" data-avatar>
      <p class="av-k">B05 / AVATAR</p><p class="av-k2">MOCHI / PERSONA DIGITAL</p>
      <div class="av-face"><img src="/media/avatar-frontal.webp" alt="Avatar digital da marca, de frente" /><video muted playsinline preload="auto" tabindex="-1" aria-hidden="true" data-avatar-video><source src="/media/avatar-mochi-muse.mp4" type="video/mp4" /><source src="/media/avatar-mochi-muse.webm" type="video/webm" /></video></div>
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
    <nav class="ep-nav" aria-label="Navegação entre etapas">''')
rep("for path, html_ in [('metodo/despertar'","from etapas_mp import manifestacao, permanencia\nfor path, html_ in [('metodo/despertar'")
rep("revelacao, 'revelacao'))]:","revelacao, 'revelacao')),\n                    ('metodo/manifestacao', page('Manifestação · Método Satori · Mochi Brothers', 'Manifestação: desenvolvimento da estrutura digital da marca.', manifestacao, 'manifestacao')),\n                    ('metodo/permanencia', page('Permanência · Método Satori · Mochi Brothers', 'Permanência: conteúdo e acompanhamento para manter a marca em movimento.', permanencia, 'permanencia'))]:")
open(p,'w',encoding='utf-8').write(s); print('patched')
