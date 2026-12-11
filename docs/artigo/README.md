# Artigo: revisões e erros de declaração na base da Anatel

Material do artigo em preparação sobre revisões e erros de declaração na base de acessos
de banda larga fixa da Anatel, recorte do Estado do Rio de Janeiro.

- `artigo.md`: rascunho do artigo (estudo de caso), com marcas `[REF: ...]` onde faltam referências.
- `resultados.json` e `resultados.md`: todos os números do artigo, gerados por
  `scripts/artigo/analise.py`. O texto cita esses arquivos; nenhum número é digitado à mão.

Para reproduzir, na raiz do repositório:

```bash
git fetch --unshallow        # só se o clone for raso
python3 scripts/artigo/analise.py
```

O script só usa a biblioteca padrão do Python. Ele lê o histórico do Git (artefatos de
cada ingestão) e o retrato mais recente de `data/arquivo-anatel`. Cada nova publicação da
Anatel arquivada acrescenta um par comparável ao resultado 1.
