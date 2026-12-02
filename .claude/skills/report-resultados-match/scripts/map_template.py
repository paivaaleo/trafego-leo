#!/usr/bin/env python3
"""Lê o modelo já convertido em Google Slides e grava template_ids.json (IDs reais por nome).

Uso:
  1. read_presentation do modelo com fields:
       slides.objectId, slides.pageElements.objectId, slides.pageElements.description,
       slides.pageElements.size, slides.pageElements.transform
     e salve a resposta em um arquivo (a ferramenta já salva respostas grandes em disco).
  2. python3 map_template.py <resposta.json> --manifest modelo-report-match.manifest.json \
         --template-id <ID do modelo> --out ../template_ids.json

Só precisa rodar de novo se o modelo for reconstruído (build_template_pptx.py + novo upload).
"""
import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("resposta")
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--template-id", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    r = json.loads(Path(a.resposta).read_text(encoding="utf-8"))
    r = r.get("content", r)
    man = json.loads(Path(a.manifest).read_text(encoding="utf-8"))
    tipos = man["slides"]
    slides = r["slides"]
    if len(slides) != len(tipos):
        raise SystemExit(f"O modelo tem {len(slides)} slides; o manifesto espera {len(tipos)}.")
    ids, base = {}, {}
    for s in slides:
        for el in s.get("pageElements", []):
            nome = el.get("description")
            if not nome:
                continue
            ids[nome] = el["objectId"]
            sz, tr = el.get("size", {}), el.get("transform", {})
            if nome.startswith("br") and sz:
                base[nome] = {"w": sz["width"]["magnitude"], "h": sz["height"]["magnitude"],
                              "sx": tr.get("scaleX", 1), "sy": tr.get("scaleY", 1)}
    grupos = {}
    for el in man["elementos"]:
        if el["grupo"]:
            grupos.setdefault(el["grupo"], []).append(el["nome"])
    faltam = [e["nome"] for e in man["elementos"] if e["nome"] not in ids and e["nome"] not in ("b_logo",)]
    if faltam:
        raise SystemExit("Elementos do manifesto que não aparecem no modelo: " + ", ".join(faltam[:10]))
    out = {"template_id": a.template_id, "slides": {t: s["objectId"] for t, s in zip(tipos, slides)},
           "ids": ids, "grupos": grupos, "barra": man["barra"], "base_barras": base}
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok: {a.out} ({len(ids)} elementos, {len(grupos)} grupos, slides: {out['slides']})")


if __name__ == "__main__":
    main()
