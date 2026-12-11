# Revisões e erros de declaração em dados administrativos abertos: o caso dos acessos de banda larga fixa no Rio de Janeiro

**Danilo Valim**
Universidade Federal Rural do Rio de Janeiro (UFRRJ). ORCID 0009-0009-7250-6151.

*Rascunho. Todos os números vêm de `docs/artigo/resultados.json`, gerado por
`scripts/artigo/analise.py`. Marcas `[REF: ...]` indicam referências a buscar e conferir;
nenhuma foi incluída de memória.*

## Resumo

Bases administrativas abertas são usadas para medir mercados e orientar decisões, mas
registram o que os informantes declaram, quando declaram. Este estudo de caso examina a base
de acessos de banda larga fixa publicada pela Anatel, no recorte do Estado do Rio de Janeiro
(jan/2024 a set/2026, 1.379 prestadoras), a partir de um pipeline aberto e reprodutível que
versiona cada publicação. Em duas revisões observadas, o último mês de cada publicação foi
corrigido para cima em 2,1% e 2,2% na publicação seguinte; de 85% a 95% da correção veio de
prestadoras que ainda não tinham declarado. A revisão inverteu o sinal da variação mensal
aparente (de −1,40% para +0,47% em jul/2026) e reduziu o índice Herfindahl-Hirschman do mês
em cerca de 4%. Na série completa, padrões compatíveis com erro de declaração são frequentes:
96 quedas isoladas seguidas de retorno, em 64 prestadoras com ao menos 1.000 acessos. Sem
tratamento, as dez maiores variações percentuais do mês são todas de prestadoras com menos
de 1.000 acessos; com piso de base e exclusão de retornos, nenhuma delas permanece. O
estudo propõe regras simples, aplicáveis só com dados públicos, para tratar o último mês
como preliminar e separar artefatos de declaração de mudanças de mercado.

**Palavras-chave:** dados administrativos; qualidade de dados; revisão de dados; dados abertos;
banda larga fixa; concentração de mercado.

## 1. Introdução

Indicadores de mercado calculados a partir de registros administrativos herdam as
propriedades do processo de registro. Na base de acessos de banda larga fixa da Anatel, cada
prestadora declara mensalmente os acessos ativos por município, tecnologia e faixa de
velocidade, e a agência republica a base a cada mês, revisando competências já publicadas
[REF: documentação da base de acessos da Anatel].

Para quem usa a base, isso cria dois problemas. O primeiro é temporal: o mês mais recente
chega incompleto, porque parte das prestadoras declara com atraso. O segundo é pontual: uma
prestadora pode declarar zero ou uma fração da sua base num mês e voltar ao patamar no
seguinte, o que aparece nos dados como perda e recuperação de clientes que não ocorreram.

A literatura sobre revisão de estatísticas oficiais trata o primeiro problema em indicadores
macroeconômicos [REF: revisões de estatísticas oficiais, real-time data]. A literatura de
qualidade de dados trata o segundo como detecção de anomalias [REF: qualidade de dados
administrativos; detecção de anomalias em séries de painel]. Há pouca evidência sobre como
os dois problemas afetam indicadores de mercado calculados a partir de bases setoriais
abertas no Brasil [REF: verificar trabalhos com a base da Anatel].

Este artigo responde a três perguntas, no recorte do Estado do Rio de Janeiro:

- **Q1.** Qual o tamanho e a origem das revisões entre publicações consecutivas da base?
- **Q2.** Com que frequência aparecem padrões compatíveis com erro de declaração?
- **Q3.** Quanto esses fenômenos alteram indicadores usuais (variação mensal, concentração,
  listas de maiores crescimentos)?

A contribuição é empírica e metodológica: medidas de revisão e de prevalência obtidas com um
pipeline aberto, e regras de tratamento que podem ser aplicadas por qualquer usuário da base.

## 2. Dados e método

### 2.1 Fonte

Base de acessos de banda larga fixa da Anatel, arquivo anual em CSV, filtrada para os 92
municípios do Rio de Janeiro pelo código IBGE [REF: Anatel, dados abertos]. As prestadoras são
identificadas pela raiz do CNPJ, o que agrupa registros da mesma empresa com grafias
diferentes do nome.

### 2.2 Pipeline e versionamento

O processamento é feito pelo NETRANK RJ, software aberto do autor (DOI 10.5281/zenodo.22839933),
que baixa a base mensalmente, carrega um banco relacional e gera artefatos agregados
versionados no Git. Desde 18/11/2026, cada publicação distinta também é guardada em retrato
completo (competência × município × prestadora × tecnologia), identificado por hash SHA-256.

O histórico tem 7 ingestões; 4 delas reprocessaram a mesma publicação e produziram resultados
idênticos, o que indica que o pipeline é determinístico e que as diferenças observadas vêm da
fonte. Os artefatos de duas ingestões de setembro/2026 continham arquivos de demonstração de
uma versão anterior do software, identificáveis pela raiz de CNPJ; foram excluídos.

### 2.3 Medidas

- **Revisão (Q1).** Para cada par de publicações consecutivas, a diferença no total de
  acessos, no número de prestadoras e no HHI de cada competência comum. *Prestadoras
  tardias* são as ausentes do último mês na primeira publicação e presentes na seguinte.
- **Padrões de erro (Q2).** Três regras, aplicadas à publicação mais recente:
  - *retorno após queda isolada*: o mês cai abaixo de 50% do anterior e o seguinte volta a
    ao menos 80%, para prestadoras com ao menos 1.000 acessos;
  - *saída abrupta*: a prestadora desaparece de um município onde tinha ao menos 20% da
    base e ao menos 100 acessos;
  - *salto isolado*: o total do Estado num mês se afasta 5% ou mais da média dos dois
    vizinhos, que ficam a até 3% entre si.
- **Efeito (Q3).** A variação mensal aparente e a revisada do último mês; o HHI antes e
  depois da revisão; a lista das dez maiores variações percentuais sem tratamento e com
  tratamento (piso de 1.000 acessos e exclusão de retornos), na comparação entre os dois
  meses mais recentes já revisados.

## 3. Resultados

### 3.1 Revisões entre publicações (Q1)

Duas publicações novas da Anatel foram observadas no período (tabela 1).

**Tabela 1.** Revisão do último mês na publicação seguinte.

| Último mês | Acessos (1ª publicação) | Acessos (revisado) | Revisão | Prestadoras | HHI | Prestadoras tardias | Parcela da revisão |
|---|---|---|---|---|---|---|---|
| jul/2026 | 4.258.767 | 4.350.038 | +2,14% | 804 → 875 | 1.398 → 1.340 | 57 | 85,4% |
| ago/2026 | 4.246.494 | 4.341.698 | +2,24% | 813 → 880 | 1.409 → 1.349 | 56 | 94,8% |

Nos dois casos, o último mês foi revisado para cima em pouco mais de 2%, e a maior parte da
revisão veio de prestadoras que não constavam na primeira publicação. A mediana de acessos
dessas prestadoras foi de 410 e 244,5, respectivamente: são empresas pequenas. Os três meses
anteriores também mudaram, em magnitudes menores (de +0,03% a +0,52%).

### 3.2 Padrões compatíveis com erro de declaração (Q2)

Na publicação de 18/11/2026 (33 competências), a regra de retorno após queda isolada
encontrou 96 eventos em 64 prestadoras, distribuídos em 26 meses, com no máximo 11 eventos
no mesmo mês. Foram encontradas 39 saídas abruptas municipais, sem concentração no último
mês (2 casos, contra mediana de 1 nos demais). O total do Estado tem um salto isolado em
out/2024 (+7,27% em relação à média dos meses vizinhos).

### 3.3 Efeito sobre os indicadores (Q3)

A revisão inverteu a leitura do mês: em jul/2026, a primeira publicação indicava queda de
1,40% em relação a junho; a revisada, alta de 0,47%. Em ago/2026, a queda aparente de 2,38%
passou a 0,37%. O HHI do último mês caiu cerca de 4% com a revisão, porque a ausência de
prestadoras pequenas concentra artificialmente a distribuição.

Na comparação jul → ago/2026, as dez maiores variações percentuais sem tratamento são todas
de prestadoras com menos de 1.000 acessos no mês de partida, com variações de 169,8% a
467.000% (de 2 para 9.342 acessos). Com piso de base e exclusão de retornos, a lista passa
a variações de 9,7% a 63,7%, em prestadoras de 1.017 a 8.825 acessos, sem nenhuma
prestadora em comum com a lista sem tratamento.

## 4. Discussão

Os resultados indicam que o último mês da base não deve ser comparado diretamente ao mês
anterior: a declaração tardia de prestadoras pequenas produz uma queda aparente que
desaparece na publicação seguinte. Para análises mensais, uma alternativa simples é tratar o
último mês como preliminar e calcular variações sobre o penúltimo, já revisado na maior
parte.

O efeito sobre a concentração é menos óbvio e talvez mais relevante para quem usa a base em
análises de mercado: um HHI calculado sobre o mês preliminar superestima a concentração. A
direção do viés é previsível, porque quem atrasa são as prestadoras pequenas.

As regras de tratamento usadas aqui dependem só dos dados publicados e de dois parâmetros
(piso de base e limiares de queda e retorno). Elas não corrigem números: sinalizam
observações que não devem ser lidas como mudança de mercado.

## 5. Limitações

- **Poucas revisões observadas.** Os resultados de Q1 vêm de duas publicações. A regularidade
  do padrão depende de mais pares, que o arquivo de publicações passou a coletar.
- **Ausência de verdade de campo.** Não há dados independentes sobre a base de clientes.
  Uma correção posterior da Anatel não prova erro, e a falta de correção não prova acerto.
- **Regras sem avaliação de precisão.** Os padrões de Q2 são compatíveis com erro de
  declaração, mas não foram validados por rotulagem independente.
- **Prestadoras que saíram.** O histórico agregado guarda arquivo apenas das prestadoras
  presentes no último mês de cada publicação; a análise de tardias mede quem apareceu, não
  quem deixou de constar.
- **Recorte geográfico.** Apenas o Estado do Rio de Janeiro.

## 6. Conclusão

Em bases administrativas republicadas mensalmente, o dado mais recente é o menos confiável e
o mais consultado. No caso estudado, a revisão do último mês foi de cerca de 2%, explicada
quase toda por declarações tardias, o bastante para inverter a variação mensal e inflar a
concentração. Padrões compatíveis com erro de declaração são frequentes na série, e listas de
maiores variações sem tratamento são dominadas por eles. O pipeline e os dados usados estão
disponíveis para reprodução; a continuação do arquivo de publicações permitirá medir a
regularidade das revisões e avaliar as regras com rotulagem independente.

## Disponibilidade de dados e código

Código, artefatos e retratos das publicações: https://github.com/DaniloSFValim/rankingprovedoresrj
(DOI 10.5281/zenodo.22839933). Os números deste texto são gerados por
`scripts/artigo/analise.py`.

## Declaração de uso de inteligência artificial

O desenvolvimento do software e a preparação deste texto contaram com assistência de
inteligência artificial (Claude Code, da Anthropic) na escrita de código, análise e redação.
Concepção, decisões de método, verificação dos resultados e responsabilidade pelo conteúdo
são do autor. *[Ajustar à política do periódico ou evento escolhido.]*

## Referências

*[A preencher após a revisão de literatura. Temas: documentação da base da Anatel; revisões de
estatísticas oficiais; qualidade de dados administrativos; detecção de anomalias em séries;
medidas de concentração (HHI); trabalhos com a base da Anatel.]*
