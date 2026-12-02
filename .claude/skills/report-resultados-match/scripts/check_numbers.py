#!/usr/bin/env python3
"""Confere o report.json antes de montar o deck.

Uso: python3 check_numbers.py report.json [--out conferencia.md]

Sai com código 1 se houver ERRO (não monte o deck até zerar). AVISO não bloqueia,
mas precisa ser lido: normalmente pede ajuste na narrativa.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fmt import COMPARATIVO_PADRAO, DESTAQUES_PADRAO, METRICAS, avaliacao, derivadas, fmt, fmt_var, variacao  # noqa: E402


def d(s):
    y, m, dd = map(int, s.split("-"))
    return date(y, m, dd)


def rotulo(p):
    a, b = d(p["inicio"]), d(p["fim"])
    if a.year == b.year:
        return f"{a:%d/%m} a {b:%d/%m/%Y}"
    return f"{a:%d/%m/%Y} a {b:%d/%m/%Y}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--out")
    a = ap.parse_args()
    r = json.loads(Path(a.report).read_text(encoding="utf-8"))
    erros, avisos = [], []

    # 1. campos obrigatórios
    for k in ("cliente", "fonte", "periodo", "periodo_anterior", "metricas"):
        if k not in r:
            erros.append(f"Falta o campo '{k}'.")
    if erros:
        return saida(erros, avisos, [], a)

    # 2. períodos
    try:
        pa, pd = r["periodo_anterior"], r["periodo"]
        ia, fa, ip, fp = d(pa["inicio"]), d(pa["fim"]), d(pd["inicio"]), d(pd["fim"])
    except Exception as e:  # noqa: BLE001
        erros.append(f"Data inválida (use AAAA-MM-DD): {e}")
        return saida(erros, avisos, [], a)
    if ia > fa or ip > fp:
        erros.append("Período com início depois do fim.")
    if fa >= ip:
        erros.append(f"O período anterior ({rotulo(pa)}) termina depois que o atual começa ({rotulo(pd)}).")
    dias_a, dias_p = (fa - ia).days + 1, (fp - ip).days + 1
    if abs(dias_a - dias_p) > 1:
        avisos.append(f"Períodos de tamanhos diferentes ({dias_a} dias antes, {dias_p} depois): a comparação pede ajuste ou aviso no deck.")
    if (ip - fa).days > 1:
        avisos.append(f"Há {(ip - fa).days - 1} dia(s) entre o fim do período anterior e o início do atual.")

    # 3. métricas brutas e derivadas
    m = r["metricas"]
    for lado in ("antes", "depois"):
        if lado not in m:
            erros.append(f"Falta metricas.{lado}.")
    if erros:
        return saida(erros, avisos, [], a)
    for lado in ("antes", "depois"):
        for k, v in m[lado].items():
            if not isinstance(v, (int, float)) or v < 0:
                erros.append(f"metricas.{lado}.{k} precisa ser número não negativo (veio {v!r}).")
        if m[lado].get("gasto") in (None, 0):
            avisos.append(f"metricas.{lado}.gasto ausente ou zero: custo por resultado e ROAS não serão calculados.")
    if erros:
        return saida(erros, avisos, [], a)
    ant, dep = derivadas(m["antes"]), derivadas(m["depois"])

    # 4. soma das campanhas contra o total
    camp = r.get("campanhas", [])
    if camp:
        sg = sum(c.get("gasto", 0) for c in camp)
        sr = sum(c.get("resultados", 0) for c in camp)
        tg, tr = dep.get("gasto"), dep.get("resultados")
        completas = r.get("campanhas_completas", False)
        for nome, soma, tot in (("gasto", sg, tg), ("resultados", sr, tr)):
            if tot in (None, 0):
                continue
            dif = (soma - tot) / tot * 100
            if soma > tot * 1.005:
                erros.append(f"A soma das campanhas ({nome}: {fmt(nome if nome != 'gasto' else 'gasto', soma)}) passa do total do período ({fmt(nome, tot)}).")
            elif completas and abs(dif) > 1:
                erros.append(f"Campanhas marcadas como completas, mas a soma de {nome} difere {fmt_var(dif)} do total.")
            elif not completas and abs(dif) > 1:
                avisos.append(f"As campanhas listadas cobrem {soma / tot * 100:.0f}% do {nome} do período (ok se for só o top; diga 'principais campanhas' no deck).")

    # 5. total independente da conta
    for lado in ("antes", "depois"):
        t = r.get("totais_conta", {}).get(lado)
        if t:
            for k, v in t.items():
                base = (ant if lado == "antes" else dep).get(k)
                if base and abs(v - base) / base > 0.01:
                    erros.append(f"Total da conta ({lado}.{k} = {fmt(k, v)}) não bate com metricas.{lado}.{k} ({fmt(k, base)}).")

    # 6. série semanal
    serie = r.get("serie", {})
    if serie.get("pontos"):
        soma_dep = sum(p["valor"] for p in serie["pontos"] if p.get("grupo") == "depois")
        res_dep = dep.get("resultados")
        if serie.get("confere_com") == "resultados" and res_dep and abs(soma_dep - res_dep) > 0.5:
            erros.append(f"A série soma {soma_dep:g} no período atual, mas resultados = {res_dep:g}.")

    # 7. tabela de conferência e alertas de métrica pior
    linhas = []
    for k in METRICAS:
        if k in ant or k in dep:
            v = variacao(ant.get(k), dep.get(k))
            av = avaliacao(k, ant.get(k), dep.get(k))
            linhas.append((METRICAS[k][0], fmt(k, ant.get(k)), fmt(k, dep.get(k)), fmt_var(v), av))
            mostradas = set(r.get("destaques") or DESTAQUES_PADRAO) | set(r.get("comparativo") or COMPARATIVO_PADRAO)
            if av == "pior" and k in mostradas:
                avisos.append(f"'{METRICAS[k][0]}' piorou ({fmt(k, ant.get(k))} → {fmt(k, dep.get(k))}). Mostre o número real e trate como ajuste na narrativa, sem esconder.")

    # 8. números citados na narrativa precisam existir nos dados
    permitidos = set()
    for k in METRICAS:
        for lado in (ant, dep):
            if k in lado:
                permitidos.add(fmt(k, lado[k]))
                permitidos.add(fmt(k, lado[k], compacto=True))
        v = variacao(ant.get(k), dep.get(k))
        if v is not None:
            permitidos.add(fmt_var(v).lstrip("+−"))
    for c in camp:
        for k in ("gasto", "resultados", "receita"):
            if k in c:
                permitidos.add(fmt(k, c[k]))
    for p in serie.get("pontos", []):
        permitidos.add(fmt("resultados", p["valor"]))
    permitidos |= set(map(str, r.get("numeros_permitidos", [])))
    texto = json.dumps(r.get("narrativa", {}), ensure_ascii=False)
    texto = re.sub(r"\d{1,2}/\d{1,2}(/\d{2,4})?", "", texto)  # datas
    achados = re.findall(r"R\$\s?\d{1,3}(?:\.\d{3})*(?:,\d+)?(?:\s?mil)?|\d+(?:,\d+)?\s?%|\d+(?:,\d+)?x|\b\d{2,3}(?:\.\d{3})*(?:,\d+)?\b", texto)
    desconhecidos = sorted({x.strip() for x in achados if x.strip().lstrip("+−") not in permitidos and not any(x.strip() == p.strip() for p in permitidos)})
    for x in desconhecidos:
        avisos.append(f"A narrativa cita '{x}', que não aparece nos dados. Corrija o texto ou inclua o número em 'numeros_permitidos' com a fonte.")

    return saida(erros, avisos, linhas, a, r, pa, pd)


def saida(erros, avisos, linhas, a, r=None, pa=None, pd=None):
    md = ["# Conferência do report", ""]
    if r and pa and pd:
        md += [f"- **Cliente:** {r['cliente']}", f"- **Fonte:** {r['fonte']}",
               f"- **Período:** {rotulo(pd)}", f"- **Comparado a:** {rotulo(pa)}", ""]
    if linhas:
        md += ["| Métrica | Antes | Depois | Variação | Leitura |", "|---|---|---|---|---|"]
        md += [f"| {x[0]} | {x[1]} | {x[2]} | {x[3]} | {x[4]} |" for x in linhas]
        md.append("")
    md += ["## Erros (bloqueiam)"] + ([f"- {e}" for e in erros] or ["- nenhum"]) + [""]
    md += ["## Avisos (leia antes de montar)"] + ([f"- {w}" for w in avisos] or ["- nenhum"]) + [""]
    md.append("**Status: " + ("ERROS, corrija antes de montar o deck" if erros else "OK para montar") + "**")
    texto = "\n".join(md)
    print(texto)
    if a.out:
        Path(a.out).write_text(texto, encoding="utf-8")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
