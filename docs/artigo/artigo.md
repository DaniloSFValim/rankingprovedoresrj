# Revisões e erros de declaração em dados administrativos abertos: o caso dos acessos de banda larga fixa no Rio de Janeiro

**Danilo Valim**
Universidade Federal Rural do Rio de Janeiro (UFRRJ). ORCID 0009-0009-7250-6151.

*Rascunho para a Revista do Serviço Público. Todos os números vêm de
`docs/artigo/resultados.json`, gerado por `scripts/artigo/analise.py`. Cada referência foi
conferida na base OpenAlex (título, autores, periódico, volume, páginas e DOI).*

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
velocidade, e a agência republica a base a cada mês, revisando competências já publicadas (ANATEL, 2026).

Para quem usa a base, isso cria dois problemas. O primeiro é temporal: o mês mais recente
chega incompleto, porque parte das prestadoras declara com atraso. O segundo é pontual: uma
prestadora pode declarar zero ou uma fração da sua base num mês e voltar ao patamar no
seguinte, o que aparece nos dados como perda e recuperação de clientes que não ocorreram.

Os dois problemas têm tradição em campos distintos, apresentada na seção 2. O primeiro é
estudado na literatura sobre revisões de estatísticas oficiais e dados em tempo real; o
segundo, na literatura de qualidade de dados administrativos e de detecção de anomalias.
Faltam medidas de como ambos afetam indicadores de mercado calculados a partir de bases
setoriais abertas no Brasil.

Este artigo responde a três perguntas, no recorte do Estado do Rio de Janeiro:

- **Q1.** Qual o tamanho e a origem das revisões entre publicações consecutivas da base?
- **Q2.** Com que frequência aparecem padrões compatíveis com erro de declaração?
- **Q3.** Quanto esses fenômenos alteram indicadores usuais (variação mensal, concentração,
  listas de maiores crescimentos)?

A contribuição é empírica e metodológica: medidas de revisão e de prevalência obtidas com um
pipeline aberto, e regras de tratamento que podem ser aplicadas por qualquer usuário da base.

## 2. Trabalhos relacionados

**Revisões e dados em tempo real.** A macroeconomia trata a diferença entre a primeira
divulgação de um indicador e suas versões posteriores como objeto de estudo. Croushore e
Stark (2001) organizaram séries com cada versão divulgada do dado, o que permite reproduzir o
que um analista sabia em cada data. Mankiw e Shapiro (1986) perguntaram se as revisões do PIB
acrescentam informação nova ou corrigem ruído, e Faust, Rogers e Wright (2005) estenderam a
análise aos países do G-7. O arquivo de publicações usado aqui segue a mesma ideia de guardar
cada versão, aplicada a uma base setorial.

**Atraso de notificação.** Em vigilância epidemiológica, casos notificados com atraso fazem
os últimos dias de uma série parecerem uma queda; o *nowcasting* estima o valor final a partir
do padrão de atraso (HÖHLE; AN DER HEIDEN, 2014). O mecanismo é o mesmo observado na base da
Anatel, em que prestadoras declaram depois do prazo.

**Qualidade de dados administrativos.** Registros administrativos são produzidos para fins
de gestão, e seu uso estatístico exige avaliar cobertura, pontualidade e consistência
(WALLGREN; WALLGREN, 2007; DAAS et al., 2009). Wang e Strong (1996) mostraram que a qualidade
percebida depende do uso, e não só da exatidão. Para dados governamentais abertos, Vetrò et al.
(2016) propuseram medidas de qualidade aplicáveis a portais públicos, e Gootzen, Daas e van
Delden (2023) discutiram a qualidade de estatísticas que combinam fontes administrativas.

**Detecção de anomalias e concentração.** As regras usadas neste estudo são casos simples de
detecção de anomalias em séries, campo revisado por Chandola, Banerjee e Kumar (2009). A
concentração é medida pelo índice de Herfindahl-Hirschman (HIRSCHMAN, 1964).

**A base no contexto brasileiro.** A trajetória da banda larga no Brasil e o papel da Anatel
na sua expansão foram analisados por Ferreira, Shima e Grudzien Neto (2024). Pequenos
provedores ganharam peso na infraestrutura de acesso do país (MOREIRA; DEL BIANCO; MARTINS,
2024), e a banda larga tem sido estudada como fator de produtividade regional (JUNG;
LÓPEZ-BAZO, 2020). Esses trabalhos tratam da expansão do serviço; na busca realizada para
este estudo (OpenAlex), não foram localizados trabalhos que meçam as revisões da base de
acessos da Anatel ou seu efeito sobre indicadores de mercado.

## 3. Dados e método

### 3.1 Fonte

Os dados de acessos de banda larga fixa (Serviço de Comunicação Multimídia) são enviados à
Anatel pelas próprias prestadoras, e a agência publica mensalmente a quantidade de acessos
(ANATEL, s.d.). A base é distribuída em arquivos anuais em CSV. Cada linha traz ano e mês da
competência, unidade da federação, município e código IBGE, nome, CNPJ e grupo econômico da
prestadora, tecnologia, faixa de velocidade contratada, tipo de pessoa e número de acessos
(ANATEL, 2026). As páginas públicas consultadas descrevem a origem e a periodicidade dos
dados, mas não informam que competências já publicadas podem ser revisadas: o usuário só
percebe a revisão se guardar e comparar versões sucessivas.

Este estudo usa o recorte dos 92 municípios do Rio de Janeiro, filtrados pelo código IBGE.
As prestadoras são identificadas pela raiz do CNPJ, o que agrupa registros da mesma empresa
com grafias diferentes do nome.

### 3.2 Pipeline e versionamento

O processamento é feito pelo NETRANK RJ, software aberto do autor (DOI 10.5281/zenodo.22839933),
que baixa a base mensalmente, carrega um banco relacional e gera artefatos agregados
versionados no Git. Desde 18/11/2026, cada publicação distinta também é guardada em retrato
completo (competência × município × prestadora × tecnologia), identificado por hash SHA-256.

O histórico tem 7 ingestões; 4 delas reprocessaram a mesma publicação e produziram resultados
idênticos, o que indica que o pipeline é determinístico e que as diferenças observadas vêm da
fonte. Os artefatos de duas ingestões de setembro/2026 continham arquivos de demonstração de
uma versão anterior do software, identificáveis pela raiz de CNPJ; foram excluídos.

### 3.3 Medidas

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

## 4. Resultados

### 4.1 Revisões entre publicações (Q1)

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

### 4.2 Padrões compatíveis com erro de declaração (Q2)

Na publicação de 18/11/2026 (33 competências), a regra de retorno após queda isolada
encontrou 96 eventos em 64 prestadoras, distribuídos em 26 meses, com no máximo 11 eventos
no mesmo mês. Foram encontradas 39 saídas abruptas municipais, sem concentração no último
mês (2 casos, contra mediana de 1 nos demais). O total do Estado tem um salto isolado em
out/2024 (+7,27% em relação à média dos meses vizinhos).

### 4.3 Efeito sobre os indicadores (Q3)

A revisão inverteu a leitura do mês: em jul/2026, a primeira publicação indicava queda de
1,40% em relação a junho; a revisada, alta de 0,47%. Em ago/2026, a queda aparente de 2,38%
passou a 0,37%. O HHI do último mês caiu cerca de 4% com a revisão, porque a ausência de
prestadoras pequenas concentra artificialmente a distribuição.

Na comparação jul → ago/2026, as dez maiores variações percentuais sem tratamento são todas
de prestadoras com menos de 1.000 acessos no mês de partida, com variações de 169,8% a
467.000% (de 2 para 9.342 acessos). Com piso de base e exclusão de retornos, a lista passa
a variações de 9,7% a 63,7%, em prestadoras de 1.017 a 8.825 acessos, sem nenhuma
prestadora em comum com a lista sem tratamento.

## 5. Discussão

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

## 6. Limitações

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

## 7. Conclusão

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

ANATEL – Agência Nacional de Telecomunicações. *Painéis de dados: acessos*. Brasília: Anatel,
s.d. Disponível em: https://informacoes.anatel.gov.br/paineis/acessos. Acesso em: 11 dez. 2026.

ANATEL – Agência Nacional de Telecomunicações. *Acessos: banda larga fixa*. Dados abertos.
Disponível em: https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/acessos_banda_larga_fixa.zip.
Acesso em: 18 nov. 2026.

CHANDOLA, V.; BANERJEE, A.; KUMAR, V. Anomaly detection: a survey. *ACM Computing Surveys*,
v. 41, n. 3, p. 1-58, 2009. DOI: 10.1145/1541880.1541882.

CROUSHORE, D.; STARK, T. A real-time data set for macroeconomists. *Journal of Econometrics*,
v. 105, n. 1, p. 111-130, 2001. DOI: 10.1016/S0304-4076(01)00072-0.

DAAS, P.; OSSEN, S.; VIS-VISSCHERS, R.; ARENDS-TÓTH, J. *Checklist for the quality evaluation
of administrative data sources*. [Local: conferir]: Statistics Netherlands, 2009. *[Conferir editora e
número do discussion paper na fonte original.]*

FAUST, J.; ROGERS, J. H.; WRIGHT, J. H. News and noise in G-7 GDP announcements. *Journal of
Money, Credit and Banking*, v. 37, n. 3, p. 403-419, 2005. DOI: 10.1353/mcb.2005.0029.

FERREIRA, M. A. N.; SHIMA, W. T.; GRUDZIEN NETO, J. A trajetória das telecomunicações e da
banda larga no Brasil: uma análise a partir da ANATEL. *Revista Eletrônica Internacional de
Economia Política da Informação, da Comunicação e da Cultura (EPTIC)*, v. 25, n. 3,
p. 86-119, 2024. DOI: 10.54786/revistaeptic.v25i3.20756.

GOOTZEN, Y.; DAAS, P.; VAN DELDEN, A. Quality framework for combining survey, administrative
and big data for official statistics. *Statistical Journal of the IAOS*, v. 39, n. 2,
p. 439-446, 2023. DOI: 10.3233/SJI-220110.

HIRSCHMAN, A. O. The paternity of an index. *American Economic Review*, v. 54, n. 5,
p. 761-762, 1964.

HÖHLE, M.; AN DER HEIDEN, M. Bayesian nowcasting during the STEC O104:H4 outbreak in Germany,
2011. *Biometrics*, v. 70, n. 4, p. 993-1002, 2014. DOI: 10.1111/biom.12194.

JUNG, J.; LÓPEZ-BAZO, E. On the regional impact of broadband on productivity: the case of
Brazil. *Telecommunications Policy*, v. 44, n. 1, 101826, 2020.
DOI: 10.1016/j.telpol.2019.05.002.

MANKIW, N. G.; SHAPIRO, M. D. *News or noise? An analysis of GNP revisions*. Cambridge, MA:
National Bureau of Economic Research, 1986. (NBER Working Paper, 1939). DOI: 10.3386/w1939.

MOREIRA, S. V.; DEL BIANCO, N. R.; MARTINS, C. F. S. Small internet providers as agents:
internalizing digital infrastructure in Brazil. In: [Organizadores e título do livro: conferir].
[Local: conferir]: Emerald, 2024. p. 9-29. DOI: 10.1108/S2050-206020240000026005.

VETRÒ, A.; CANOVA, L.; TORCHIANO, M.; MINOTAS, C. O.; IEMMA, R.; MORANDO, F. Open data quality
measurement framework: definition and application to Open Government Data. *Government
Information Quarterly*, v. 33, n. 2, p. 325-337, 2016. DOI: 10.1016/j.giq.2016.02.001.

WALLGREN, A.; WALLGREN, B. *Register-based statistics: administrative data for statistical
purposes*. [Local: conferir]: Wiley, 2007. DOI: 10.1002/9780470061350.

WANG, R. Y.; STRONG, D. M. Beyond accuracy: what data quality means to data consumers.
*Journal of Management Information Systems*, v. 12, n. 4, p. 5-33, 1996.
DOI: 10.1080/07421222.1996.11518099.
