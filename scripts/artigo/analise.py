"""Gera os números do artigo sobre revisões e erros de declaração na base da Anatel.

Uso (na raiz do repositório, com o histórico completo do Git):

    git fetch --unshallow   # só se o clone for raso
    python3 scripts/artigo/analise.py

Saídas, sobrescritas a cada execução:

    docs/artigo/resultados.json   todos os números, para citar no texto
    docs/artigo/resultados.md     as mesmas tabelas, legíveis

Fontes, ambas versionadas no repositório:

1. Histórico do Git: cada ingestão commitou os artefatos do site
   (apps/web/public/data). Comparando ingestões consecutivas em que a Anatel
   publicou uma base nova, mede-se a revisão de competências já publicadas
   (resultado 1).
2. Arquivo de publicações (data/arquivo-anatel): retrato completo da
   publicação mais recente, usado para a prevalência de padrões de erro
   (resultado 2) e para o efeito do tratamento sobre as listas (resultado 3).

Só usa a biblioteca padrão. Nenhum número é digitado à mão: o texto do artigo
deve citar resultados.json.
"""

from __future__ import annotations

import collections
import csv
import gzip
import io
import json
import re
import statistics
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "docs" / "artigo"
DADOS = "apps/web/public/data"

# Regras, iguais às do painel (CONTEXT.md e packages/core/src/serie.ts).
PISO_ESTADO = 1000
QUEDA_MAX = 0.5          # mês anterior abaixo de 50% do retrasado
RETORNO_MIN = 0.8        # mês atual de volta a ao menos 80% do retrasado
SAIDA_FRACAO = 0.20      # saída abrupta: ao menos 20% da base do município
SAIDA_MIN = 100          # e ao menos 100 acessos
SALTO_DESVIO = 0.05      # salto isolado na série do Estado
SALTO_VIZINHOS = 0.03

# Arquivos de demonstração antigos ficaram no diretório de provedores de
# algumas ingestões de setembro/2026. Têm raiz de CNPJ com oito dígitos iguais.
ID_DEMO = re.compile(r"^cnpj:(\d)\1{7}$")


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(RAIZ), *args], text=True)


def json_no_commit(commit: str, caminho: str):
    return json.loads(git("show", f"{commit}:{caminho}"))


# ------------------------------------------------------------- ingestões


def ingestoes() -> list[dict]:
    """Commits de ingestão, do mais antigo ao mais recente."""
    linhas = git(
        "log", "--reverse", "--format=%H %ad", "--date=short",
        "--grep=^Atualiza dados da Anatel", "--", f"{DADOS}/estado/serie.json",
    ).split("\n")
    saida = []
    for linha in filter(None, linhas):
        commit, data = linha.split()
        try:
            meta = json_no_commit(commit, f"{DADOS}/meta.json")
            serie = json_no_commit(commit, f"{DADOS}/estado/serie.json")
        except subprocess.CalledProcessError:
            continue
        if meta.get("procedencia", {}).get("dadosDemonstrativos"):
            continue
        saida.append({
            "commit": commit[:9],
            "data": data,
            "competenciaFinal": meta["procedencia"]["competenciaFinal"],
            "serie": {p["competencia"]: p for p in serie},
        })
    return saida


def series_provedores(commit: str) -> dict[str, dict[str, int]]:
    """Série de acessos no Estado de cada prestadora com arquivo próprio."""
    nomes = git("ls-tree", "--name-only", f"{commit}:{DADOS}/provedores").split()
    saida = {}
    for nome in nomes:
        if nome == "index.json":
            continue
        d = json_no_commit(commit, f"{DADOS}/provedores/{nome}")
        if ID_DEMO.match(d["id"]):
            continue
        saida[d["id"]] = {
            p["competencia"]: p["acessos"] for p in d.get("serie", []) if p.get("acessos")
        }
    return saida


def pct(a: float, b: float) -> float | None:
    return None if not b else round(100 * (a / b - 1), 2)


def resultado_revisoes(lista: list[dict]) -> dict:
    """Resultado 1: o que muda entre publicações consecutivas da Anatel."""
    publicacoes = []
    for a, b in zip(lista, lista[1:]):
        comuns = sorted(set(a["serie"]) & set(b["serie"]))
        mudancas = [
            c for c in comuns
            if a["serie"][c]["totalAcessos"] != b["serie"][c]["totalAcessos"]
        ]
        if not mudancas:
            continue  # reingestão da mesma publicação

        ultimo = a["competenciaFinal"]
        pa, pb = a["serie"][ultimo], b["serie"][ultimo]
        anterior = sorted(c for c in a["serie"] if c < ultimo)[-1]

        prov_a, prov_b = series_provedores(a["commit"]), series_provedores(b["commit"])
        tardias = [
            s[ultimo] for pid, s in prov_b.items()
            if ultimo in s and ultimo not in prov_a.get(pid, {})
        ]
        revisao = pb["totalAcessos"] - pa["totalAcessos"]

        publicacoes.append({
            "antes": {"commit": a["commit"], "data": a["data"]},
            "depois": {"commit": b["commit"], "data": b["data"]},
            "ultimoMes": ultimo,
            "acessosAntes": pa["totalAcessos"],
            "acessosDepois": pb["totalAcessos"],
            "revisaoAbsoluta": revisao,
            "revisaoPercentual": pct(pb["totalAcessos"], pa["totalAcessos"]),
            "prestadorasAntes": pa["numeroProvedores"],
            "prestadorasDepois": pb["numeroProvedores"],
            "hhiAntes": round(pa["hhi"], 1),
            "hhiDepois": round(pb["hhi"], 1),
            "variacaoAparenteUltimoMes": pct(pa["totalAcessos"], a["serie"][anterior]["totalAcessos"]),
            "variacaoRevisadaUltimoMes": pct(pb["totalAcessos"], b["serie"][anterior]["totalAcessos"]),
            "mesAnterior": anterior,
            "prestadorasTardias": len(tardias),
            "acessosTardios": sum(tardias),
            "parcelaDaRevisaoPorTardias": round(100 * sum(tardias) / revisao, 1) if revisao else None,
            "medianaAcessosTardias": statistics.median(tardias) if tardias else None,
            "outrasCompetenciasRevisadas": [
                {
                    "competencia": c,
                    "antes": a["serie"][c]["totalAcessos"],
                    "depois": b["serie"][c]["totalAcessos"],
                    "percentual": pct(b["serie"][c]["totalAcessos"], a["serie"][c]["totalAcessos"]),
                }
                for c in mudancas if c != ultimo
            ],
        })
    reingestoes = sum(
        1 for a, b in zip(lista, lista[1:])
        if all(a["serie"][c]["totalAcessos"] == b["serie"][c]["totalAcessos"]
               for c in set(a["serie"]) & set(b["serie"]))
    )
    return {"ingestoes": len(lista), "reingestoesSemMudanca": reingestoes, "publicacoes": publicacoes}


# ------------------------------------------------- arquivo de publicações


def ler_retrato() -> tuple[dict, list[dict]]:
    indice = json.loads((RAIZ / "data/arquivo-anatel/indice.json").read_text())
    entrada = indice["publicacoes"][-1]
    bruto = gzip.decompress((RAIZ / "data/arquivo-anatel" / entrada["arquivo"]).read_bytes())
    linhas = list(csv.DictReader(io.StringIO(bruto.decode())))
    for linha in linhas:
        linha["acessos"] = int(linha["acessos"])
    return entrada, linhas


def resultado_prevalencia(linhas: list[dict]) -> dict:
    """Resultado 2: com que frequência os padrões de erro aparecem."""
    meses = sorted({l["competencia"] for l in linhas})
    estado = collections.defaultdict(collections.Counter)      # empresa -> mês -> acessos
    local = collections.defaultdict(collections.Counter)       # (município, empresa) -> mês
    total_mun = collections.defaultdict(collections.Counter)   # município -> mês
    for l in linhas:
        estado[l["empresa_id"]][l["competencia"]] += l["acessos"]
        local[(l["codigo_ibge"], l["empresa_id"])][l["competencia"]] += l["acessos"]
        total_mun[l["codigo_ibge"]][l["competencia"]] += l["acessos"]

    retornos = []
    for emp, s in estado.items():
        v = [s.get(m, 0) for m in meses]
        for i in range(2, len(v)):
            a, b, c = v[i - 2], v[i - 1], v[i]
            if a >= PISO_ESTADO and b < QUEDA_MAX * a and c >= RETORNO_MIN * a:
                retornos.append({"empresa": emp, "mesQueda": meses[i - 1]})

    saidas = collections.Counter()
    for (mun, _emp), s in local.items():
        for i in range(1, len(meses)):
            ant, atual = s.get(meses[i - 1], 0), s.get(meses[i], 0)
            base = total_mun[mun].get(meses[i - 1], 0)
            if ant >= SAIDA_MIN and atual == 0 and base and ant >= SAIDA_FRACAO * base:
                saidas[meses[i]] += 1

    total = [sum(estado[e].get(m, 0) for e in estado) for m in meses]
    saltos = []
    for i in range(1, len(meses) - 1):
        a, b, c = total[i - 1], total[i], total[i + 1]
        desvio = b / ((a + c) / 2) - 1
        if abs(desvio) >= SALTO_DESVIO and abs(c / a - 1) <= SALTO_VIZINHOS:
            saltos.append({"competencia": meses[i], "acessos": b, "desvioPercentual": round(100 * desvio, 2)})

    por_mes = collections.Counter(r["mesQueda"] for r in retornos)
    ultimo = meses[-1]
    outros = [saidas.get(m, 0) for m in meses[1:-1]]
    return {
        "competencias": len(meses),
        "periodo": [meses[0], ultimo],
        "prestadoras": len(estado),
        "retornosAposQueda": {
            "eventos": len(retornos),
            "prestadoras": len({r["empresa"] for r in retornos}),
            "mesesComEvento": len(por_mes),
            "maxEventosNumMes": max(por_mes.values()) if por_mes else 0,
        },
        "saidasAbruptasMunicipais": {
            "total": sum(saidas.values()),
            "noUltimoMes": saidas.get(ultimo, 0),
            "medianaDemaisMeses": statistics.median(outros) if outros else None,
            "porMes": dict(sorted(saidas.items())),
        },
        "saltosIsoladosEstado": saltos,
    }


def resultado_efeito(linhas: list[dict]) -> dict:
    """Resultado 3: o que o tratamento muda nas listas de maior crescimento.

    Compara o penúltimo mês com o antepenúltimo (mês consolidado), como o painel.
    """
    meses = sorted({l["competencia"] for l in linhas})
    m0, m1, m2 = meses[-4], meses[-3], meses[-2]  # retrasado, anterior, atual
    s = collections.defaultdict(collections.Counter)
    for l in linhas:
        if l["competencia"] in (m0, m1, m2):
            s[l["empresa_id"]][l["competencia"]] += l["acessos"]

    def retorno(e):
        a, b, c = s[e].get(m0, 0), s[e].get(m1, 0), s[e].get(m2, 0)
        return a >= PISO_ESTADO and b < QUEDA_MAX * a and c >= RETORNO_MIN * a

    candidatos = [e for e in s if s[e].get(m1, 0) > 0]
    var = {e: 100 * (s[e].get(m2, 0) / s[e][m1] - 1) for e in candidatos}
    bruto = sorted(candidatos, key=lambda e: -var[e])[:10]
    tratado = sorted(
        (e for e in candidatos if s[e][m1] >= PISO_ESTADO and not retorno(e)),
        key=lambda e: -var[e],
    )[:10]

    def linha(e):
        return {
            "empresa": e,
            "acessosAnterior": s[e][m1],
            "acessosAtual": s[e].get(m2, 0),
            "variacaoPercentual": round(var[e], 1),
            "abaixoDoPiso": s[e][m1] < PISO_ESTADO,
            "retornoAposQueda": retorno(e),
        }

    return {
        "comparacao": [m1, m2],
        "dezMaioresSemTratamento": [linha(e) for e in bruto],
        "dezMaioresComTratamento": [linha(e) for e in tratado],
        "semTratamentoAbaixoDoPiso": sum(s[e][m1] < PISO_ESTADO for e in bruto),
        "semTratamentoRetornos": sum(retorno(e) for e in bruto),
        "emComum": len(set(bruto) & set(tratado)),
    }


# ------------------------------------------------------------------ saída


def fmt(n) -> str:
    if n is None:
        return "—"
    if isinstance(n, float):
        return f"{n:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{n:,}".replace(",", ".")


def markdown(r: dict) -> str:
    rev, prev, efe = r["revisoes"], r["prevalencia"], r["efeito"]
    o = [
        "# Resultados do artigo",
        "",
        "Gerado por `scripts/artigo/analise.py`. Não edite à mão: rode o script de novo.",
        "",
        f"Retrato usado nos resultados 2 e 3: `{r['retrato']['arquivo']}` "
        f"({r['retrato']['competenciaInicial']} a {r['retrato']['competenciaFinal']}).",
        "",
        "## Resultado 1. Revisão entre publicações da Anatel",
        "",
        f"{rev['ingestoes']} ingestões no histórico; {rev['reingestoesSemMudanca']} reingestões "
        "sem nenhuma mudança (mesma publicação, pipeline determinístico).",
        "",
        "| Último mês | Antes | Depois | Revisão | Prestadoras | HHI | Variação aparente | Variação revisada | Tardias | Acessos tardios | Parcela da revisão |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for p in rev["publicacoes"]:
        o.append(
            f"| {p['ultimoMes']} | {fmt(p['acessosAntes'])} | {fmt(p['acessosDepois'])} | "
            f"{fmt(p['revisaoPercentual'])}% | {p['prestadorasAntes']} → {p['prestadorasDepois']} | "
            f"{fmt(p['hhiAntes'])} → {fmt(p['hhiDepois'])} | "
            f"{fmt(p['variacaoAparenteUltimoMes'])}% | {fmt(p['variacaoRevisadaUltimoMes'])}% | "
            f"{p['prestadorasTardias']} | {fmt(p['acessosTardios'])} | {fmt(p['parcelaDaRevisaoPorTardias'])}% |"
        )
    o += [
        "",
        "Variação aparente: último mês contra o anterior, na publicação em que saiu. "
        "Variação revisada: a mesma comparação na publicação seguinte. Tardias: prestadoras "
        "ausentes do último mês na primeira publicação e presentes na seguinte.",
        "",
        "## Resultado 2. Prevalência de padrões de erro de declaração",
        "",
        f"{prev['competencias']} competências, {fmt(prev['prestadoras'])} prestadoras.",
        "",
        "| Padrão | Ocorrências |",
        "|---|---|",
        f"| Retorno após queda isolada (piso {fmt(PISO_ESTADO)} acessos) | "
        f"{prev['retornosAposQueda']['eventos']} eventos em {prev['retornosAposQueda']['prestadoras']} prestadoras |",
        f"| Saída abrupta de prestadora de um município | {prev['saidasAbruptasMunicipais']['total']} "
        f"({prev['saidasAbruptasMunicipais']['noUltimoMes']} no último mês; mediana de "
        f"{fmt(prev['saidasAbruptasMunicipais']['medianaDemaisMeses'])} nos demais) |",
        f"| Salto isolado no total do Estado | "
        + (", ".join(f"{x['competencia']} ({fmt(x['desvioPercentual'])}%)" for x in prev["saltosIsoladosEstado"]) or "nenhum")
        + " |",
        "",
        f"## Resultado 3. Efeito do tratamento ({efe['comparacao'][0]} → {efe['comparacao'][1]})",
        "",
        f"Dez maiores variações percentuais sem tratamento: {efe['semTratamentoAbaixoDoPiso']} abaixo "
        f"do piso de {fmt(PISO_ESTADO)} acessos, {efe['semTratamentoRetornos']} retornos após queda. "
        f"Em comum com a lista tratada: {efe['emComum']} de 10.",
        "",
        "| Sem tratamento | Base | Variação | Com tratamento | Base | Variação |",
        "|---|---|---|---|---|---|",
    ]
    for a, b in zip(efe["dezMaioresSemTratamento"], efe["dezMaioresComTratamento"]):
        o.append(
            f"| {a['empresa']} | {fmt(a['acessosAnterior'])} | {fmt(a['variacaoPercentual'])}% | "
            f"{b['empresa']} | {fmt(b['acessosAnterior'])} | {fmt(b['variacaoPercentual'])}% |"
        )
    return "\n".join(o) + "\n"


def main() -> None:
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit("Clone raso: rode `git fetch --unshallow` antes.")
    entrada, linhas = ler_retrato()
    resultados = {
        "retrato": {k: entrada[k] for k in ("arquivo", "competenciaInicial", "competenciaFinal", "sha256")},
        "revisoes": resultado_revisoes(ingestoes()),
        "prevalencia": resultado_prevalencia(linhas),
        "efeito": resultado_efeito(linhas),
    }
    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "resultados.json").write_text(json.dumps(resultados, ensure_ascii=False, indent=2) + "\n")
    (SAIDA / "resultados.md").write_text(markdown(resultados))
    print(f"Resultados em {SAIDA.relative_to(RAIZ)}/")


if __name__ == "__main__":
    main()
