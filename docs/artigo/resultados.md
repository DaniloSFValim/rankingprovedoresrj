# Resultados do artigo

Gerado por `scripts/artigo/analise.py`. Não edite à mão: rode o script de novo.

Retrato usado nos resultados 2 e 3: `publicacao-2026-11-18.csv.gz` (2024-01 a 2026-09).

## Resultado 1. Revisão entre publicações da Anatel

7 ingestões no histórico; 4 reingestões sem nenhuma mudança (mesma publicação, pipeline determinístico).

| Último mês | Antes | Depois | Revisão | Prestadoras | HHI | Variação aparente | Variação revisada | Tardias | Acessos tardios | Parcela da revisão |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07 | 4.258.767 | 4.350.038 | 2,14% | 804 → 875 | 1.397,90 → 1.340,20 | -1,40% | 0,47% | 57 | 77.983 | 85,40% |
| 2026-08 | 4.246.494 | 4.341.698 | 2,24% | 813 → 880 | 1.409,30 → 1.349,00 | -2,38% | -0,37% | 56 | 90.279 | 94,80% |

Variação aparente: último mês contra o anterior, na publicação em que saiu. Variação revisada: a mesma comparação na publicação seguinte. Tardias: prestadoras ausentes do último mês na primeira publicação e presentes na seguinte.

## Resultado 2. Prevalência de padrões de erro de declaração

33 competências, 1.379 prestadoras.

| Padrão | Ocorrências |
|---|---|
| Retorno após queda isolada (piso 1.000 acessos) | 96 eventos em 64 prestadoras |
| Saída abrupta de prestadora de um município | 39 (2 no último mês; mediana de 1 nos demais) |
| Salto isolado no total do Estado | 2024-10 (7,27%) |

## Resultado 3. Efeito do tratamento (2026-07 → 2026-08)

Dez maiores variações percentuais sem tratamento: 10 abaixo do piso de 1.000 acessos, 0 retornos após queda. Em comum com a lista tratada: 0 de 10.

| Sem tratamento | Base | Variação | Com tratamento | Base | Variação |
|---|---|---|---|---|---|
| cnpj:05818777 | 2 | 467.000,00% | cnpj:24632856 | 1.700 | 63,70% |
| cnpj:17047165 | 3 | 56.633,30% | cnpj:11177068 | 1.285 | 41,40% |
| cnpj:33549451 | 41 | 461,00% | cnpj:46132657 | 6.324 | 22,40% |
| cnpj:42307863 | 28 | 435,70% | cnpj:22915355 | 6.865 | 21,00% |
| cnpj:27846957 | 319 | 293,10% | cnpj:09308953 | 2.960 | 16,40% |
| cnpj:42747449 | 190 | 284,70% | cnpj:32249817 | 4.533 | 15,80% |
| cnpj:64651384 | 128 | 210,90% | cnpj:63811417 | 8.825 | 14,00% |
| cnpj:55581652 | 2 | 200,00% | cnpj:10618634 | 1.636 | 12,00% |
| cnpj:21430779 | 177 | 191,50% | cnpj:34489834 | 1.395 | 10,60% |
| cnpj:22220433 | 301 | 169,80% | cnpj:33613604 | 1.017 | 9,70% |
