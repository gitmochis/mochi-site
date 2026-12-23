# Catálogo da proposta, transcrito do Figma (355:7426 · 7459 · 7487 · 7525 · 7602 · 822:5936). Sem preço por item.
# Item: (código, nome, em qual plano está incluído, descrição, obrigatório)
T, P, L, F = 'Incluído em todos os planos', 'Incluído a partir do Pro', 'Incluído no Plus', 'Fora dos planos · sob consulta'
TERMS = [('anual', 'Anual', 'Compromisso de 12 meses.'), ('6m', '6 meses', 'Compromisso de 6 meses.'), ('livre', 'Sem fidelidade', 'Sem compromisso de permanência.')]
# Matriz comercial de 21/12: (chave, nome, [anual, 6 meses, sem fidelidade], frase, escopo, fase)
PLANS = [
 ('basic', 'Basic', ['R$ 3.000', 'R$ 3.500', 'R$ 4.000'], 'A marca acorda e começa a ser vista.', ['Diagnóstico e direção estratégica de marca', 'Estratégia de crescimento', 'Planejamento de conteúdo', 'Produção e gestão de conteúdo para Instagram e Facebook', 'Presença digital contínua'], 'Despertar'),
 ('pro', 'Pro', ['R$ 5.000', 'R$ 5.500', 'R$ 6.000'], 'A marca passa a ser escolhida.', ['Estratégia e posicionamento de marca', 'Marca (construção da identidade)', 'Site institucional', 'Estratégia de crescimento', 'Planejamento e produção de conteúdo', 'Gestão de anúncios', 'Instagram, Facebook, TikTok e LinkedIn'], 'Domínio'),
 ('plus', 'Plus', ['R$ 7.000', 'R$ 7.500', 'R$ 8.000'], 'A marca vira uma referência que fica.', ['Tudo do Pro', 'Gestão de conteúdo no YouTube (5 redes ao todo)', 'Criação de comunidade', 'Gestão contínua da comunidade', 'Apoio a eventos'], 'Legado')]
# V: citado na matriz, mas com limites e volumes ainda em validação comercial.
V = ' · escopo a confirmar'
STAGES = [
 ('a', 'A', 'Despertar', 'DESPERTAR', 'A · DIAS 1–20', ['Encontrar o norte.', 'Identificação do valor e compreensão do negócio.'], [
  ('A01', 'Entrevista e diagnóstico', T, 'Compreensão da história, dos desafios, do mercado e das oportunidades da empresa.', True),
  ('A02', 'Arquitetura de dados', T, 'Organização do conhecimento, construção do DNA digital e estruturação do agente da marca.', True)]),
 ('b', 'B', 'Revelação', 'REVELAÇÃO', 'B · DIAS 21–50', ['Revelar o valor.', 'Construção estratégica da marca e de sua diferenciação.'], [
  ('B01', 'Estratégia de marca', P, 'Propósito, posicionamento, público, diferenciação e proposta de valor.', False),
  ('B02', 'Direção criativa', P, 'Pesquisa de referências, moodboards e definição do universo criativo.', False),
  ('B03', 'Identidade verbal e visual', P + V, 'Construção da linguagem e expressão da marca.', False),
  ('B04', 'Branding Book', P + V, 'Documentação da estratégia, identidade e diretrizes de aplicação.', False),
  ('B05', 'Avatar', F, 'Desenvolvimento da persona digital da marca.', False),
  ('B06', 'Founder Led Growth', L + V, 'Construção do posicionamento e da autoridade do fundador.', False)]),
 ('c', 'C', 'Manifestação', 'MANIFESTAÇÃO', 'C · DIAS 51–60', ['Ganhar o mundo.', 'Transformação da estratégia em presença de mercado e oportunidades de crescimento.'], [
  ('C01', 'Estratégia de crescimento', T, 'Definição dos objetivos, canais de aquisição e oportunidades comerciais.', False),
  ('C02', 'Site e ecossistema digital', P, 'Desenvolvimento da estrutura digital da marca.', False),
  ('C03', 'Estratégia de conteúdo', T, 'Definição das linhas editoriais, narrativas, formatos e canais.', False),
  ('C04', 'Canais e lançamento', P, 'Preparação dos pontos de contato e lançamento da marca.', False),
  ('C05', 'Criação de comunidade', L, 'Construção do sistema de crenças, rituais e calls de pertencimento.', False),
  ('C06', 'Estruturação de anúncios', P, 'Preparação das contas, rastreamento e estrutura inicial de campanhas.', False)]),
 ('d', 'D', 'Permanência', 'PERMANÊNCIA', 'D · CONTÍNUA', ['Atravessar o tempo.', 'Gestão, proteção e evolução contínua do valor da marca.'], [
  ('D01', 'Frequência e cadência', T, 'Planejamento contínuo da presença digital.', True),
  ('D02', 'Gestão de canais sociais', 'Basic: 2 redes · Pro: 4 redes · Plus: 5 redes', 'Criação, produção e distribuição de conteúdos estáticos, carrosséis, vídeos, motions e roteiros.', False),
  ('D03', 'Gestão de Founder Led Growth', L + V, 'Fortalecimento contínuo da presença e autoridade do fundador.', False),
  ('D04', 'Gestão de anúncios', P, 'Acompanhamento, testes e otimização das campanhas.', False),
  ('D05', 'Gestão de comunidade', L, 'Desenvolvimento de relacionamentos, rituais e experiências de pertencimento.', False),
  ('D06', 'Inteligência de mercado e desempenho', F, 'Monitoramento de mercado, concorrentes, indicadores e oportunidades.', False),
  ('D07', 'Advisor e gestão estratégica', F, 'Aconselhamento, acompanhamento do negócio e direcionamento estratégico.', False),
  ('D08', 'Gestão do ecossistema digital', F, 'Manutenção e evolução das estruturas digitais contratadas.', False)]),
 ('x', 'X', 'Avulsos', 'SERVIÇOS AVULSOS', 'X', ['Por execução · Amplie a produção quando precisar'], [
  ('X01', 'Captação', F, 'Sessão local de até 2 horas + 4 vídeos curtos editados inclusos.', False),
  ('X02', 'Edição de vídeos curtos (Reels/Shorts)', F, 'Final até 1 min. Edições adicionais às 4 incluídas em cada captação.', False),
  ('X03', 'Edição de vídeos longos (YouTube/treinamento)', F, 'Final até 15 min; bruto até 60 min. Multicâmera e excedentes à parte.', False),
  ('X04', 'Captação (diária)', F, 'Duração e equipe a definir. Valor a orçar.', False),
  ('X05', 'Vídeo por Avatar', F, 'Até 60 segundos. Criação do avatar contratada separadamente.', False),
  ('X06', 'Vídeo Motion', F, 'Até 30 segundos.', False),
  ('X07', 'Cobertura de eventos por fotos', F, 'Escopo, equipe, duração e entregas acordados por evento.', False),
  ('X08', 'Cobertura de eventos por vídeos', F, 'Escopo, equipe, duração e entregas acordados por evento.', False),
  ('X09', 'Deslocamento', F, 'Perímetro e localidade acordados; trajetos extras à parte.', False),
  ('X10', 'Despesas de viagem', F, 'Hospedagem, alimentação e despesas aprovadas.', False),
  ('X11', 'Edição avançada', F, 'Multicâmera, complexidade e excedentes.', False),
  ('X12', 'Consumo extra de IA', F, 'Consumo de produção adicional aprovado.', False),
  ('X13', 'Custos com ferramentas dedicadas', F, 'Licenças e ferramentas dedicadas com escopo aprovado.', False),
  ('X14', 'Integração / personalização de plataformas', F, 'Extensões não incluídas no ecossistema digital (C02).', False),
  ('X15', 'Hora extra de captação', F, 'Horas adicionais de captação.', False),
  ('X16', 'Motion avançado', F, 'Complexidade e duração a definir.', False),
  ('X17', 'Evento / ativação', 'Apoio a eventos incluído no Plus', 'Execução, equipe e estrutura a definir.', False)]),
]
