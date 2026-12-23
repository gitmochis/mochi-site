# Home v3 (Figma 355:6959, revisão de 23/12): menu sem "Método", etapas antes do manifesto,
# descrições das frentes (componente 627:4516) e cards Atrair/Conectar/Converter interativos (1.3).
import os, re
ROOT = os.path.join(os.path.dirname(__file__), '..')
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()

# menu do topo sem MÉTODO
s = s.replace('          <a class="pill" href="/metodo/"><span class="pill__t">MÉTODO</span></a>\n', '', 1)

# descrições do acordeão
D = [('O valor que você carrega precisa ser percebido.', 'Estratégia, posicionamento e identidade para traduzir sua história em uma marca com voz própria, reconhecível e desejada.'),
     ('Sua marca merece um lugar próprio no mundo.', 'Um ambiente digital que traduz sua marca, acolhe quem chega e transforma interesse em oportunidades comerciais.'),
     ('Aparecer é fácil. Ser lembrado é outra história.', 'Conteúdo com frequência, cadência, naturalidade e intenção para conquistar atenção, construir confiança e aproximar sua marca da decisão de compra.'),
     ('Não basta alcançar mais. É preciso alcançar quem importa.', 'Campanhas orientadas pela estratégia de crescimento, com testes e acompanhamento para aproximar sua oferta das pessoas certas.'),
     ('Existem marcas que as pessoas seguem. E marcas às quais pertencem.', 'Criamos e cultivamos espaços de conexão, experiências e rituais para que as pessoas encontrem significado em fazer parte da sua marca.')]
it = iter(D)
s = re.sub(r'<p class="acc__lead">.*?</p><p class="acc__sub">.*?</p>', lambda m: (lambda d: f'<p class="acc__lead">{d[0]}</p><p class="acc__sub">{d[1]}</p>')(next(it)), s)

# cards Atrair / Conectar / Converter
C = [('01', 'Atrair', 'Estratégia e conteúdo para a marca ser vista por quem importa.'),
     ('02', 'Conectar', 'Presença constante para criar confiança e proximidade.'),
     ('03', 'Converter', 'Site, anúncios e canais que levam a pessoa até o contato.')]
cards = ''.join(f'<button class="ccard is-{i + 1}{" is-open" if i == 2 else ""}" type="button" aria-expanded="{"true" if i == 2 else "false"}" data-ccard="{i}"><span class="ccard__n">{n}</span><b class="ccard__t">{t}</b><span class="ccard__d">{d}</span></button>' for i, (n, t, d) in enumerate(C))
s = re.sub(r'<div class="cons__cards" aria-label="Atrair, conectar, converter">.*?</div>\n        <h3', f'<div class="cons__cards" role="group" aria-label="Atrair, conectar, converter" data-ccards>{cards}</div>\n        <h3', s, count=1, flags=re.S)

# etapas: links para as 4 páginas
s = s.replace('<button type="button" class="stg__a" data-stage="2"><span class="stg__n">03</span><span class="stg__t">MANIFESTAÇÃO</span></button>',
              '<a href="/metodo/manifestacao/" class="stg__a" data-stage="2"><span class="stg__n">03</span><span class="stg__t">MANIFESTAÇÃO</span></a>')
s = s.replace('<button type="button" class="stg__a" data-stage="3"><span class="stg__n">04</span><span class="stg__t">PERMANÊNCIA</span></button>',
              '<a href="/metodo/permanencia/" class="stg__a" data-stage="3"><span class="stg__n">04</span><span class="stg__t">PERMANÊNCIA</span></a>')

# ordem: etapas (Jornada do método) antes do manifesto
a = s.index('    <!-- 06 / MANIFESTO -->'); b = s.index('    <!-- 09 / ETAPAS DO MÉTODO SATORI -->')
manif = s[a:b]
e_end = s.index('</section>', b) + len('</section>\n')
etapas = s[b:e_end]
s = s[:a] + etapas + '\n' + manif.rstrip() + '\n' + s[e_end:]
open(p, 'w', encoding='utf-8').write(s)
print('ok', s.count('data-ccard='), s.count('/metodo/manifestacao/'), s.index('ETAPAS') < s.index('06 / MANIFESTO'))
