# Home v2 (Figma 355:6959): hero/intro com copy nova, Consultoria, Planos, Manifesto novo e Etapas do Método.
# Remove a lista de trabalhos e o carrossel do Método da Home (o carrossel vai para /metodo/satori/).
import os, re
ROOT = os.path.join(os.path.dirname(__file__), '..')
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
ARROW = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M4.16667 15.8333L15.8333 4.16667M15.8333 15.8333V4.16667H4.16667" stroke-width="1.5" stroke="currentColor"/></svg>'
CHEV = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M10 3.5v13M4.5 11l5.5 5.5 5.5-5.5" stroke="currentColor" stroke-width="1.4"/></svg>'

# 1) hero: 3 linhas novas + frase e botão
s = re.sub(r'<h1 class="hero__title".*?</h1>', '''<h1 class="hero__title" aria-label="Vamos vencer o algoritmo e levar sua marca onde poucos conseguem chegar.">
        <span class="hero__line n1" data-reveal="right" aria-hidden="true">Vamos vencer o algoritmo</span>
        <span class="hero__line n2" data-reveal="left" aria-hidden="true">e levar sua marca onde</span>
        <span class="hero__line n3" data-reveal="right" aria-hidden="true">poucos conseguem chegar.</span>
      </h1>
      <p class="hero__tag" data-hero-tag>Nós traçamos a rota. Você constrói o legado.</p>
      <a class="btn hero__btn" href="/contato/" data-hero-tag><span class="btn__label">Entre em contato com nosso time</span><span class="btn__arrow">''' + ARROW + '''</span></a>''', s, count=1, flags=re.S)

# 2) intro: textos novos
s = re.sub(r'<p class="intro__p" data-split-descr>.*?</a>\n    </section>', '''<p class="intro__p n1" data-split-descr>O que te trouxe até aqui não é o que vai te levar para as próximas décadas.</p>
      <p class="intro__p n2" data-split-descr>Você já construiu uma história. Agora, precisa de uma marca à altura do futuro que deseja construir.</p>
      <p class="intro__small" data-batch>Nós traçamos a rota entre o que você conquistou e tudo o que ainda pode se tornar.</p>
      <a class="btn intro__btn" href="/metodo/" data-batch>
        <span class="btn__label">Conheça a rota.</span>
        <span class="btn__arrow">''' + ARROW + '''</span>
      </a>
    </section>''', s, count=1, flags=re.S)

# 3) pega as artes das etapas do carrossel antigo antes de remover
cards = re.findall(r'<div class="card__media.*?</div>\n            <p class="card__k">', s, flags=re.S)
arts = [c.replace('\n            <p class="card__k">', '') for c in cards]
assert len(arts) == 4, len(arts)

# 4) remove lista de trabalhos + carrossel do Método
a = s.index('    <!-- 04 / CASES E JORNADA -->'); b = s.index('    <!-- 06 / MANIFESTO -->')
FRENTES = [('Marca', 'Seja escolhido pelo seu valor, não apenas pelo preço.', 'Estratégia, identidade e diferenciação.'),
           ('Site', 'Transforme interesse em oportunidades.', 'Experiência digital, estrutura e conversão.'),
           ('Redes sociais', 'Seja lembrado antes que precisem de você.', 'Planejamento, frequência, cadência e conteúdo.'),
           ('Anúncios', 'Alcance quem ainda não descobriu seu valor.', 'Campanhas, testes e otimização.'),
           ('Comunidade', 'Transforme clientes em pessoas que pertencem.', 'Crenças, rituais e relacionamento.')]
acc = '\n'.join(f'''          <div class="acc__item" data-acc-item>
            <button class="acc__head" type="button" aria-expanded="false" aria-controls="acc-{i}" id="acc-h{i}"><span class="acc__n">{i + 1:02d}</span><span class="acc__t">{t}</span><span class="acc__ic">{CHEV}</span></button>
            <div class="acc__body" id="acc-{i}" role="region" aria-labelledby="acc-h{i}"><div class="acc__in"><p class="acc__lead">{l}</p><p class="acc__sub">{d}</p></div></div>
          </div>''' for i, (t, l, d) in enumerate(FRENTES))
PLANS = [('basic', 'Despertar', 'Basic', 'O primeiro passo para deixar de passar despercebida.', ['Estratégia de crescimento', 'Planejamento de conteúdo', 'Instagram e Facebook'], 'Direção e presença contínua. Não inclui branding completo ou site.', (3000, 3500, 4000)),
         ('pro', 'Domínio', 'Pro', 'De ser vista a ser escolhida.', ['Marca e site', 'Estratégia de crescimento', 'Anúncios', 'Instagram, Facebook, TikTok e LinkedIn'], 'Marca, conteúdo e mídia trabalhando em uma única direção.', (5000, 5500, 6000)),
         ('plus', 'Legado', 'Plus', 'De ser escolhida a se tornar parte da história.', ['Tudo do plano Pro', 'YouTube', 'Criação e gestão de comunidade', 'Apoio a eventos'], 'Expansão com pertencimento e continuidade para além das plataformas.', (7000, 7500, 8000))]
fmt = lambda v: f'R$ {v:,}'.replace(',', '.')
plans = '\n'.join(f'''          <article class="plan{' is-feature' if k == 'pro' else ''}" data-plan="{k}">
            <p class="plan__k">{st}</p><h3 class="plan__t">{n}</h3><p class="plan__d">{d}</p>
            <p class="plan__price"><span class="plan__v" data-price data-prices="{'|'.join(fmt(v) for v in vals)}">{fmt(vals[0])}</span><span class="plan__m">/mês</span></p>
            <ul class="plan__list">{''.join(f'<li>{x}</li>' for x in li)}</ul>
            <p class="plan__note">{note}</p>
            <a class="plan__cta" href="/contato/">Conversar sobre o {n}<svg width="18" height="18" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5" stroke="currentColor" stroke-width="1.4"/></svg></a>
          </article>''' for k, st, n, d, li, note, vals in PLANS)
new_mid = f'''    <!-- 07 / CONSULTORIA -->
    <section class="cons" id="consultoria" aria-labelledby="cons-t">
      <div class="cons__in">
        <p class="cons__k" data-batch>CONSULTORIA DE MARCA &amp; CRESCIMENTO</p>
        <h2 class="cons__t" id="cons-t" data-split-lines>Não é sobre fazer mais.<br>É sobre fazer sentido.</h2>
        <p class="cons__p" data-split-descr>Não queremos apenas que sua marca apareça. Queremos que ela seja escolhida hoje e lembrada amanhã.</p>
        <div class="cons__cards" aria-label="Atrair, conectar, converter">
          <div class="ccard is-1" data-batch><span>01</span><b>Atrair</b></div>
          <div class="ccard is-2" data-batch><span>02</span><b>Conectar</b></div>
          <div class="ccard is-3" data-batch><span>03</span><b>Converter</b></div>
        </div>
        <h3 class="cons__h" data-batch>Uma direção. Múltiplas frentes.</h3>
        <div class="acc" data-acc>
{acc}
        </div>
        <a class="cons__link" href="#planos" data-batch>Conhecer os planos <svg width="18" height="18" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5" stroke="currentColor" stroke-width="1.4"/></svg></a>
        <p class="cons__note" data-batch>As frentes variam conforme o plano. A estratégia é contínua, com acompanhamento, aprendizado e ajustes. Alcance e vendas não são garantidos.</p>
      </div>
    </section>

    <!-- 08 / PLANOS -->
    <section class="plans" id="planos" aria-labelledby="plans-t" data-plans>
      <h2 class="plans__t" id="plans-t" data-split-lines>Toda grande jornada<br><span class="c-muted2">começa com uma decisão.</span></h2>
      <p class="plans__p" data-split-descr>Não importa em que ponto da história sua marca está. Importa onde ela pode chegar. Escolha a parceria que faz sentido para o seu próximo capítulo.</p>
      <div class="ptabs" role="tablist" aria-label="Condição contratual">
        <span class="ptabs__ind" aria-hidden="true" data-ptab-ind></span>
        <button class="ptab is-on" role="tab" aria-selected="true" type="button" data-ptab="0" data-cond="Compromisso de 12 meses.">Anual</button>
        <button class="ptab" role="tab" aria-selected="false" tabindex="-1" type="button" data-ptab="1" data-cond="Compromisso de 6 meses.">6 meses</button>
        <button class="ptab" role="tab" aria-selected="false" tabindex="-1" type="button" data-ptab="2" data-cond="Sem compromisso de permanência.">Sem fidelidade</button>
      </div>
      <p class="plans__cond" aria-live="polite" data-cond-text>Compromisso de 12 meses.</p>
      <div class="plans__grid">
{plans}
      </div>
    </section>

'''
s = s[:a] + new_mid + s[b:]

# 5) manifesto: frases novas (desktop e mobile)
M = ['O algoritmo muda.', 'Nós traçamos a rota.', 'A atenção é o começo.', 'O sentido cria vínculos.', 'O presente se conquista.', 'O futuro se constrói.', 'O tempo passa.', 'O legado permanece.']
rows = re.findall(r'(<p class="mr(?: is-90)?" style="[^"]*">)[^<]*(</p>)', s)
it = iter(M)
s = re.sub(r'(<p class="mr(?: is-90)?" style="[^"]*">)[^<]*(</p>)', lambda m: m.group(1) + next(it) + m.group(2), s)
it2 = iter(M)
s = re.sub(r'(<p class="mrm" style="[^"]*">)[^<]*(</p>)', lambda m: m.group(1) + next(it2) + m.group(2), s)
s = s.replace('style="--l:26;--t:80.24">O algoritmo', 'style="--l:26;--t:80">O algoritmo')

# 6) etapas do Método depois do manifesto
STAGES = [('01', 'DESPERTAR', '/metodo/despertar/', 350, 388, 360), ('02', 'REVELAÇÃO', '/metodo/revelacao/', 486, 524, 500),
          ('03', 'MANIFESTAÇÃO', None, 289, 327, 640), ('04', 'PERMANÊNCIA', None, 378, 416, 780)]
items = []
for i, (n, t, href, nx, tx, ty) in enumerate(STAGES):
    tag = f'a href="{href}"' if href else 'button type="button"'
    end = 'a' if href else 'button'
    items.append(f'<li class="stg__i{" is-on" if i == 0 else ""}" style="--nx:{nx};--tx:{tx};--ty:{ty}"><{tag} class="stg__a" data-stage="{i}"><span class="stg__n">{n}</span><span class="stg__t">{t}</span></{end}></li>')
arts_html = ''.join(f'<div class="stg__art{" is-on" if i == 0 else ""}" data-stage-art="{i}" aria-hidden="true">{a}</div>' for i, a in enumerate(arts))
stages = f'''
    <!-- 09 / ETAPAS DO MÉTODO SATORI -->
    <section class="stg" id="metodo" aria-label="Etapas do Método Satori" data-stages>
      <div class="stg__arts">{arts_html}</div>
      <ol class="stg__list">{''.join(items)}</ol>
      <p class="stg__k">MÉTODO SATORI</p>
      <a class="btn stg__btn" href="/metodo/" data-batch><span class="btn__label">Conheça o método</span><span class="btn__arrow">{ARROW}</span></a>
    </section>
'''
m_end = s.index('</section>', s.index('<section class="manifesto"')) + len('</section>')
s = s[:m_end] + '\n' + stages + s[m_end:]

# 7) links do menu
s = s.replace('<a href="#metodo" data-menu-link>', '<a href="/metodo/" data-menu-link>')
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))
