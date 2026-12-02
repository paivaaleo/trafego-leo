#!/usr/bin/env python3
"""Gera os pedidos que preenchem a CÓPIA do modelo com os números do report.

Uso:
  python3 fill_report.py report.json [--ids ../template_ids.json] [--out requests.json]

Saída: lista JSON para o campo `requests` de update_presentation (cerca de 10 a 20 KB).
Rode check_numbers.py antes. Todo número exibido é calculado aqui a partir dos valores brutos.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_numbers import rotulo  # noqa: E402
from fmt import COMPARATIVO_PADRAO, DESTAQUES_PADRAO, METRICAS, delta_txt, derivadas, fmt  # noqa: E402

PX = 6350
BLUE, MUTE2, CARD2 = (0.0, 0.2902, 0.6784), (0.451, 0.4706, 0.5098), (0.7765, 0.8157, 0.8941)
AVISOS = []
LIM = {"resumo": 180, "ranking": 170, "aprendizado": 115, "passo": 110, "fechamento": 150, "prox_resumo": 150, "leitura": 150}


def curto(p):
    from datetime import date
    a, b = (date(*map(int, p["inicio"].split("-"))), date(*map(int, p["fim"].split("-"))))
    return f"{a:%d/%m} a {b:%d/%m}"


def lim(txt, chave, onde):
    if len(txt) > LIM[chave]:
        AVISOS.append(f"{onde}: {len(txt)} caracteres (ideal até {LIM[chave]}); pode não caber na caixa.")
    return txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--ids", default=str(Path(__file__).parent.parent / "template_ids.json"))
    ap.add_argument("--out")
    a = ap.parse_args()
    r = json.loads(Path(a.report).read_text(encoding="utf-8"))
    T = json.loads(Path(a.ids).read_text(encoding="utf-8"))
    ids, slides, grupos, base, B = T["ids"], T["slides"], T["grupos"], T["base_barras"], T["barra"]
    nar = r.get("narrativa", {})
    ant, dep = derivadas(r["metricas"]["antes"]), derivadas(r["metricas"]["depois"])
    res_rot = r.get("resultado_rotulo", "resultados")
    rot = lambda k: (res_rot.capitalize() if k == "resultados" else METRICAS[k][0])  # noqa: E731
    disp = [k for k in COMPARATIVO_PADRAO if ant.get(k) is not None and dep.get(k) is not None]
    destaques = (r.get("destaques") or [k for k in DESTAQUES_PADRAO if k in disp])[:4]
    comparativo = (r.get("comparativo") or disp)[:5]

    val, estilos, apagar, extras = {}, [], [], []
    rep = lambda k, v: val.__setitem__(k, str(v))  # noqa: E731

    rep("CLIENTE", r["cliente"].upper())
    rep("PERIODO", rotulo(r["periodo"]))
    rep("RESUMO", lim(nar.get("resumo", ""), "resumo", "narrativa.resumo"))
    rep("FONTE", f"Fonte: {r['fonte']} · Período: {rotulo(r['periodo'])} · Comparado a: {rotulo(r['periodo_anterior'])}")

    def cor_texto(nome, rgbc):
        estilos.append({"updateTextStyle": {"objectId": ids[nome], "textRange": {"type": "ALL"},
                        "style": {"foregroundColor": {"opaqueColor": {"rgbColor": dict(zip(("red", "green", "blue"), rgbc))}}},
                        "fields": "foregroundColor"}})

    for i, k in enumerate(destaques, 1):
        a_, d_ = ant.get(k), dep.get(k)
        v = fmt(k, d_, compacto=True)
        rep(f"K{i}V", v)
        rep(f"K{i}L", rot(k))
        rep(f"K{i}A", "Antes: " + fmt(k, a_, compacto=True))
        dt, tom = delta_txt(k, a_, d_)
        rep(f"K{i}D", dt + (" (menor é melhor)" if k == "custo_por_resultado" and dt.startswith("▼") else ""))
        if tom == "neutro":
            cor_texto(f"kp{i}_del", MUTE2)
        if len(v) > 9:
            estilos.append({"updateTextStyle": {"objectId": ids[f"kp{i}_val"], "textRange": {"type": "ALL"},
                            "style": {"fontSize": {"magnitude": 24 if len(v) <= 12 else 20, "unit": "PT"}}, "fields": "fontSize"}})
    for i in range(len(destaques) + 1, 5):
        apagar += grupos[f"kpi{i}"]

    rep("HA", "ANTES · " + curto(r["periodo_anterior"]))
    rep("HD", "DEPOIS · " + curto(r["periodo"]))
    for i, k in enumerate(comparativo, 1):
        a_, d_ = ant.get(k), dep.get(k)
        rep(f"R{i}M", rot(k))
        rep(f"R{i}A", fmt(k, a_, compacto=True))
        rep(f"R{i}D", fmt(k, d_, compacto=True))
        dt, tom = delta_txt(k, a_, d_)
        rep(f"R{i}V", dt)
        if tom == "neutro":
            cor_texto(f"cp{i}_v", MUTE2)
    for i in range(len(comparativo) + 1, 6):
        apagar += grupos[f"row{i}"]

    usados = ["cover", "kpis", "comp"]
    serie = r.get("serie", {})
    pts = serie.get("pontos", [])[:10]
    if pts:
        usados.append("bars")
        rep("S_TITULO", serie.get("titulo", "Evolução no período"))
        rep("S_LEITURA", lim(serie.get("leitura", ""), "leitura", "serie.leitura"))
        n, mx = len(pts), (max(p["valor"] for p in pts) or 1)
        slot = B["area_w"] / n
        bw = min(B["w"], slot * 0.62)
        for i, pt in enumerate(pts, 1):
            h = max(6.0, pt["valor"] / mx * B["max_h"])
            x = B["area_x"] + (i - 1) * slot + (slot - bw) / 2
            cx = x + bw / 2
            bb = base[f"br{i}_bar"]
            extras.append({"updatePageElementTransform": {"objectId": ids[f"br{i}_bar"], "applyMode": "ABSOLUTE", "transform": {
                "scaleX": round(bw * PX / bb["w"], 6), "scaleY": round(h * PX / bb["h"], 6),
                "translateX": int(x * PX), "translateY": int((B["base_y"] - h) * PX), "unit": "EMU"}}})
            for suf, dy in (("val", -44), ("lbl", 14)):
                bv = base[f"br{i}_{suf}"]
                lw = bv["w"] * bv["sx"]
                ty = (B["base_y"] - h + dy) if suf == "val" else (B["base_y"] + dy)
                extras.append({"updatePageElementTransform": {"objectId": ids[f"br{i}_{suf}"], "applyMode": "ABSOLUTE", "transform": {
                    "scaleX": bv["sx"], "scaleY": bv["sy"], "translateX": int(cx * PX - lw / 2), "translateY": int(ty * PX), "unit": "EMU"}}})
            if pt.get("grupo") == "depois":
                extras.append({"updateShapeProperties": {"objectId": ids[f"br{i}_bar"], "shapeProperties": {"shapeBackgroundFill": {
                    "solidFill": {"color": {"rgbColor": dict(zip(("red", "green", "blue"), BLUE))}}}}, "fields": "shapeBackgroundFill.solidFill.color"}})
            rep(f"B{i}V", fmt(serie.get("formato", "resultados"), pt["valor"], compacto=True))
            rep(f"B{i}L", pt["label"])
        for i in range(n + 1, 11):
            apagar += grupos[f"bar{i}"]

    camp = [c for c in r.get("campanhas", []) if c.get("resultados")][:3]
    if camp:
        usados.append("rank")
        rep("RANK_TXT", lim(nar.get("ranking", ""), "ranking", "narrativa.ranking"))
        for i, c in enumerate(camp, 1):
            rep(f"C{i}N", c["nome"].upper())
            det = f"{fmt('resultados', c['resultados'])} {res_rot} com {fmt('gasto', c['gasto'])} ({fmt('custo_por_resultado', c['gasto'] / c['resultados'])} cada)"
            rep(f"C{i}D", det)
        for i in range(len(camp) + 1, 4):
            apagar += grupos[f"rank{i}"]

    cri = r.get("criativos", [])[:3]
    if cri:
        usados.append("cri")
        for i, c in enumerate(cri, 1):
            rep(f"V{i}N", c["nome"])
            det = c.get("detalhe", "")
            if c.get("resultados") is not None:
                det = f"{fmt('resultados', c['resultados'])} {res_rot} · {fmt('gasto', c['gasto'])} investidos"
            rep(f"V{i}D", det)
            if c.get("imagem_url"):
                extras.append({"replaceAllShapesWithImage": {"imageUrl": c["imagem_url"], "imageReplaceMethod": "CENTER_CROP",
                                                             "containsText": {"text": f"{{{{IMG{i}}}}}", "matchCase": True}}})
            else:
                rep(f"IMG{i}", "")
        for i in range(len(cri) + 1, 4):
            apagar += grupos[f"cri{i}"]

    apr = nar.get("aprendizados", [])[:4]
    if apr:
        usados.append("apr")
        for i, t in enumerate(apr, 1):
            rep(f"A{i}", lim(t, "aprendizado", f"aprendizado {i}"))
        for i in range(len(apr) + 1, 5):
            apagar += grupos[f"apr{i}"]

    passos = nar.get("proximos_passos", [])[:4]
    if passos:
        usados.append("prox")
        rep("PROX_RESUMO", lim(nar.get("proximos_resumo", ""), "prox_resumo", "narrativa.proximos_resumo"))
        for i, s in enumerate(passos, 1):
            rep(f"P{i}R", s.get("prazo", "").upper())
            rep(f"P{i}T", s["titulo"])
            rep(f"P{i}X", lim(s.get("texto", ""), "passo", f"passo {i}"))
        for i in range(len(passos) + 1, 5):
            apagar += grupos[f"step{i}"]

    usados.append("end")
    rep("FECH", lim(nar.get("fechamento", ""), "fechamento", "narrativa.fechamento"))
    ag = r.get("agencia", {})
    for i, k in enumerate(("nome", "site", "email"), 1):
        if ag.get(k):
            rep({1: "AG_NOME", 2: "AG_SITE", 3: "AG_EMAIL"}[i], ag[k].upper())
        else:
            apagar += grupos[f"ag{i}"]

    reqs = [{"replaceAllText": {"containsText": {"text": "{{%s}}" % k, "matchCase": True}, "replaceText": v}} for k, v in val.items()]
    num = 0
    for tipo in usados:
        if tipo in ("cover", "end"):
            continue
        num += 1
        reqs.append({"replaceAllText": {"containsText": {"text": "{{N}}", "matchCase": True}, "replaceText": str(num), "pageObjectIds": [slides[tipo]]}})
    reqs += extras + estilos
    reqs += [{"deleteObject": {"objectId": ids[n]}} for n in apagar]
    reqs += [{"deleteObject": {"objectId": sid}} for tipo, sid in slides.items() if tipo not in usados]

    texto = json.dumps(reqs, ensure_ascii=False, separators=(",", ":"))
    if a.out:
        Path(a.out).write_text(texto, encoding="utf-8")
    else:
        print(texto)
    sys.stderr.write(f"{len(reqs)} pedidos, {len(texto) / 1024:.1f} KB; slides usados: {', '.join(usados)}\n")
    for w in AVISOS:
        sys.stderr.write("AVISO: " + w + "\n")


if __name__ == "__main__":
    main()
