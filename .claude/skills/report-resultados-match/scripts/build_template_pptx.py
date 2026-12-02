#!/usr/bin/env python3
"""Gera o MODELO do report como .pptx (roda uma vez). O Drive converte o .pptx em Google Slides.

Uso: python3 build_template_pptx.py --out modelo-report-match.pptx [--logo-png logo.png]
Requer: pip install python-pptx

Padrão visual: deck de proposta da Match no Canva, 1920x1080 px, Montserrat, degradê
cinza->branco, acento azul #004AAD, logo Match no canto inferior esquerdo.

Cada elemento recebe um nome/texto alternativo (ex.: kp1_val). Depois da conversão, map_template.py
lê o Slides e grava os IDs reais. Os textos-marcador ({{K1V}}, {{R2M}}...) são trocados pelo
fill_report.py a cada report.
"""
import argparse
import json
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Pt

PX = 6350  # EMU por px (1920 px = 13,333 in)
W, H, MX = 1920, 1080, 88
BLUE, LOGO, INK = "004AAD", "1B6AC0", "0E0F11"
MUTE, MUTE2 = "4F555E", "737882"
CARD, CARD2, WHITE = "C6D0E4", "A5B4D0", "FFFFFF"
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
FONTES = {300: ("Montserrat Light", False), 400: ("Montserrat", False), 500: ("Montserrat Medium", False),
          600: ("Montserrat SemiBold", False), 700: ("Montserrat", True), 800: ("Montserrat ExtraBold", False)}
MANIFESTO = []  # (slide_idx, nome, grupo)


def e(px):
    return Emu(int(round(px * PX)))


def rgb(h):
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def nomear(shape, nome, grupo, idx):
    shape.name = nome
    shape._element.xpath("./p:nvSpPr/p:cNvPr")[0].set("descr", nome)
    MANIFESTO.append({"slide": idx, "nome": nome, "grupo": grupo})


def caixa(slide, idx, nome, kind, x, y, w, h, fill=None, alpha=1.0, outline=None, ow=2, raio=None, grupo=None, ph=None, ph_px=8):
    s = slide.shapes.add_shape(kind, e(x), e(y), e(w), e(h))
    s.shadow.inherit = False
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
        if alpha < 1:
            clr = s._element.xpath("./p:spPr/a:solidFill/a:srgbClr")[0]
            etree.SubElement(clr, "{%s}alpha" % NS["a"]).set("val", str(int(alpha * 100000)))
    if outline is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = rgb(outline)
        s.line.width = Pt(ow * 0.5)
    if raio is not None and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = raio
    if ph:
        tf = s.text_frame
        tf.text = ph
        r = tf.paragraphs[0].runs[0]
        r.font.size = Pt(ph_px * 0.5)
        r.font.color.rgb = rgb(CARD)
    nomear(s, nome, grupo, idx)
    return s


def texto(slide, idx, nome, x, y, w, h, runs, size, weight=400, cor=INK, align="START", ancora="TOP", line=1.0, grupo=None):
    if isinstance(runs, str):
        runs = [(runs, weight, cor)]
    tb = slide.shapes.add_textbox(e(x), e(y), e(w), e(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"TOP": MSO_ANCHOR.TOP, "MIDDLE": MSO_ANCHOR.MIDDLE, "BOTTOM": MSO_ANCHOR.BOTTOM}[ancora]
    p = tf.paragraphs[0]
    p.alignment = {"START": PP_ALIGN.LEFT, "CENTER": PP_ALIGN.CENTER, "END": PP_ALIGN.RIGHT}[align]
    p.line_spacing = line
    for t, wt, c in runs:
        partes = t.split("\n")
        for k, parte in enumerate(partes):
            if k > 0:
                p = tf.add_paragraph()
                p.alignment = {"START": PP_ALIGN.LEFT, "CENTER": PP_ALIGN.CENTER, "END": PP_ALIGN.RIGHT}[align]
                p.line_spacing = line
            if parte:
                r = p.add_run()
                r.text = parte
                nome_f, negrito = FONTES[wt]
                r.font.name = nome_f
                r.font.bold = negrito
                r.font.size = Pt(size * 0.5)
                r.font.color.rgb = rgb(c)
    nomear(tb, nome, grupo, idx)
    return tb


def fundo(slide):
    f = slide.background.fill
    f.gradient()
    f.gradient_angle = 0
    st = f.gradient_stops
    st[0].position, st[0].color.rgb = 0.0, rgb("A8A8A8")
    st[1].position, st[1].color.rgb = 1.0, rgb("FEFEFE")


def moldura(slide, idx, secao, logo_png):
    texto(slide, idx, "b_sec", MX, 92, 700, 30, secao, 15, 600, MUTE2)
    texto(slide, idx, "b_rep", W - MX - 700, 92, 700, 30, "RELATÓRIO DE RESULTADOS", 15, 600, MUTE2, "END")
    texto(slide, idx, "b_num", W - MX - 120, 1000, 120, 30, "{{N}}", 14, 600, MUTE2, "END")
    texto(slide, idx, "b_foot", 250, 1008, 1350, 40, "{{FONTE}}", 13, 500, MUTE2)
    if logo_png:
        pic = slide.shapes.add_picture(logo_png, e(MX), e(950), height=e(88))
        nomear(pic, "b_logo", None, idx)
    else:
        texto(slide, idx, "b_logo", MX, 925, 140, 110, "M", 104, 800, LOGO)


def titulo(slide, idx, nome, t, size=84, x=MX, y=210, w=940, h=320):
    return texto(slide, idx, nome, x, y, w, h, t, size, 800, INK, line=0.92)


def descricao(slide, idx, nome, t, x=1068, y=236, w=764, h=300, size=24):
    return texto(slide, idx, nome, x, y, w, h, t, size, 400, MUTE, line=1.2)


RR, OV, RC = MSO_SHAPE.ROUNDED_RECTANGLE, MSO_SHAPE.OVAL, MSO_SHAPE.RECTANGLE


def s_cover(s, i, logo):
    texto(s, i, "cv_cli", MX, 250, 800, 30, "{{CLIENTE}}", 17, 800, BLUE)
    texto(s, i, "cv_tit", MX, 300, 1240, 300, [("RELATÓRIO\n", 800, INK), ("DE RESULTADOS", 300, INK)], 104, line=0.92)
    caixa(s, i, "cv_pill", RR, MX, 690, 600, 96, fill=WHITE, raio=0.5)
    texto(s, i, "cv_per", MX + 40, 690, 440, 96, "{{PERIODO}}", 24, 700, INK, ancora="MIDDLE")
    caixa(s, i, "cv_dot", OV, MX + 500, 706, 64, 64, fill=BLUE)
    texto(s, i, "cv_logo", 1290, 280, 520, 520, "M", 470, 800, LOGO, "CENTER", "MIDDLE")


def s_kpis(s, i, logo):
    moldura(s, i, "RESULTADOS", logo)
    titulo(s, i, "kp_tit", "Resultados do período")
    descricao(s, i, "kp_res", "{{RESUMO}}")
    gap, cw, ch, y0 = 28, 415, 330, 580
    for k in range(1, 5):
        x, g = MX + (k - 1) * (cw + gap), f"kpi{k}"
        caixa(s, i, f"kp{k}_card", RR, x, y0, cw, ch, outline=BLUE, ow=3, raio=0.08, grupo=g)
        texto(s, i, f"kp{k}_val", x + 32, y0 + 38, cw - 64, 100, f"{{{{K{k}V}}}}", 60, 800, BLUE, grupo=g)
        texto(s, i, f"kp{k}_lbl", x + 32, y0 + 150, cw - 64, 70, f"{{{{K{k}L}}}}", 24, 700, INK, line=1.05, grupo=g)
        texto(s, i, f"kp{k}_ant", x + 32, y0 + 232, cw - 64, 34, f"{{{{K{k}A}}}}", 19, 500, MUTE2, grupo=g)
        texto(s, i, f"kp{k}_del", x + 32, y0 + 270, cw - 64, 40, f"{{{{K{k}D}}}}", 22, 800, BLUE, grupo=g)


def s_comp(s, i, logo):
    moldura(s, i, "ANTES E DEPOIS", logo)
    titulo(s, i, "cp_tit", "Antes e depois", size=72, y=170, w=1744, h=120)
    cols = {"a": 760, "d": 1090, "v": 1450}
    texto(s, i, "cp_ha", cols["a"], 322, 300, 28, "{{HA}}", 14, 700, MUTE2)
    texto(s, i, "cp_hd", cols["d"], 322, 330, 28, "{{HD}}", 14, 700, BLUE)
    texto(s, i, "cp_hv", cols["v"], 322, 300, 28, "VARIAÇÃO", 14, 700, MUTE2)
    y, rh, gap = 362, 96, 14
    for k in range(1, 6):
        g = f"row{k}"
        caixa(s, i, f"cp{k}_band", RR, MX, y, 1744, rh, fill=CARD, alpha=0.62, raio=0.2, grupo=g)
        caixa(s, i, f"cp{k}_dot", OV, MX + 36, y + rh / 2 - 11, 22, 22, fill=BLUE, grupo=g)
        texto(s, i, f"cp{k}_m", MX + 90, y, 580, rh, f"{{{{R{k}M}}}}", 26, 700, INK, ancora="MIDDLE", grupo=g)
        texto(s, i, f"cp{k}_a", cols["a"], y, 300, rh, f"{{{{R{k}A}}}}", 26, 500, MUTE, ancora="MIDDLE", grupo=g)
        texto(s, i, f"cp{k}_d", cols["d"], y, 330, rh, f"{{{{R{k}D}}}}", 32, 800, BLUE, ancora="MIDDLE", grupo=g)
        texto(s, i, f"cp{k}_v", cols["v"], y, 360, rh, f"{{{{R{k}V}}}}", 26, 800, BLUE, ancora="MIDDLE", grupo=g)
        y += rh + gap


BAR = {"w": 120, "h0": 100, "base_y": 880, "area_x": MX, "area_w": 1744, "max_h": 300}


def s_bars(s, i, logo):
    moldura(s, i, "EVOLUÇÃO", logo)
    titulo(s, i, "br_tit", "{{S_TITULO}}")
    descricao(s, i, "br_des", "{{S_LEITURA}}")
    for k in range(1, 11):
        x, g = MX + (k - 1) * 100, f"bar{k}"
        caixa(s, i, f"br{k}_bar", RR, x, BAR["base_y"] - BAR["h0"], BAR["w"], BAR["h0"], fill=CARD2, raio=0.1, grupo=g)
        texto(s, i, f"br{k}_val", x - 20, BAR["base_y"] - BAR["h0"] - 44, BAR["w"] + 40, 36, f"{{{{B{k}V}}}}", 22, 800, INK, "CENTER", grupo=g)
        texto(s, i, f"br{k}_lbl", x - 30, BAR["base_y"] + 14, BAR["w"] + 60, 30, f"{{{{B{k}L}}}}", 16, 600, MUTE, "CENTER", grupo=g)


def s_rank(s, i, logo):
    moldura(s, i, "CAMPANHAS", logo)
    titulo(s, i, "rk_tit", "O que mais funcionou", w=820)
    texto(s, i, "rk_txt", MX, 560, 780, 200, "{{RANK_TXT}}", 24, 400, MUTE, line=1.2)
    y = 236
    for k in range(1, 4):
        g = f"rank{k}"
        caixa(s, i, f"rk{k}_card", RR, 980, y, 852, 200, fill=CARD, alpha=0.75, raio=0.12, grupo=g)
        caixa(s, i, f"rk{k}_box", RR, 1012, y + 40, 120, 120, fill=WHITE, raio=0.14, grupo=g)
        texto(s, i, f"rk{k}_num", 1012, y + 40, 120, 120, str(k), 56, 800, BLUE, "CENTER", "MIDDLE", grupo=g)
        texto(s, i, f"rk{k}_nom", 1164, y + 36, 640, 70, f"{{{{C{k}N}}}}", 22, 800, BLUE, line=1.0, grupo=g)
        texto(s, i, f"rk{k}_det", 1164, y + 112, 640, 70, f"{{{{C{k}D}}}}", 22, 500, INK, line=1.15, grupo=g)
        y += 222


def s_cri(s, i, logo):
    moldura(s, i, "CRIATIVOS", logo)
    titulo(s, i, "cr_tit", "Criativos que se destacaram", w=1500, h=200)
    cw = 540
    gap = (1744 - 3 * cw) / 2
    ch = int(cw * 0.56)
    for k in range(1, 4):
        x, g = MX + (k - 1) * (cw + gap), f"cri{k}"
        caixa(s, i, f"cr{k}_img", RC, x, 330, cw, ch, fill=CARD, alpha=0.75, grupo=g, ph=f"{{{{IMG{k}}}}}", ph_px=7)
        texto(s, i, f"cr{k}_nom", x, 330 + ch + 24, cw, 70, f"{{{{V{k}N}}}}", 24, 800, INK, line=1.05, grupo=g)
        texto(s, i, f"cr{k}_det", x, 330 + ch + 100, cw, 120, f"{{{{V{k}D}}}}", 20, 500, MUTE, line=1.2, grupo=g)


def s_apr(s, i, logo):
    moldura(s, i, "APRENDIZADOS", logo)
    titulo(s, i, "ap_tit", "O que aprendemos", w=820)
    y, ch, gap = 230, 170, 22
    for k in range(1, 5):
        g = f"apr{k}"
        caixa(s, i, f"ap{k}_card", RR, 980, y, 852, ch, fill=CARD, alpha=0.75, raio=0.12, grupo=g)
        caixa(s, i, f"ap{k}_dw", OV, 1012, y + ch / 2 - 44, 88, 88, fill=WHITE, grupo=g)
        caixa(s, i, f"ap{k}_dt", OV, 1042, y + ch / 2 - 14, 28, 28, fill=BLUE, grupo=g)
        texto(s, i, f"ap{k}_txt", 1130, y, 670, ch, f"{{{{A{k}}}}}", 24, 600, INK, ancora="MIDDLE", line=1.15, grupo=g)
        y += ch + gap


def s_prox(s, i, logo):
    moldura(s, i, "PRÓXIMOS PASSOS", logo)
    titulo(s, i, "px_tit", "Próximos passos")
    descricao(s, i, "px_res", "{{PROX_RESUMO}}")
    caixa(s, i, "px_bar", RR, MX, 650, 1744, 44, fill=BLUE, raio=0.5)
    col = 1744 / 4
    for k in range(1, 5):
        x, g = MX + (k - 1) * col, f"step{k}"
        caixa(s, i, f"px{k}_nd", OV, x + 2, 654, 36, 36, fill=WHITE, outline=BLUE, ow=3, grupo=g)
        texto(s, i, f"px{k}_pr", x, 600, col - 20, 30, f"{{{{P{k}R}}}}", 16, 800, BLUE, grupo=g)
        texto(s, i, f"px{k}_ti", x, 728, col - 30, 80, f"{{{{P{k}T}}}}", 28, 800, INK, line=1.0, grupo=g)
        texto(s, i, f"px{k}_tx", x, 818, col - 30, 140, f"{{{{P{k}X}}}}", 20, 500, MUTE, line=1.2, grupo=g)


def s_end(s, i, logo):
    caixa(s, i, "en_pan", RC, 0, 0, 760, H, fill=BLUE)
    texto(s, i, "en_txt", 80, 330, 600, 520, "{{FECH}}", 32, 600, WHITE, line=1.25)
    titulo(s, i, "en_tit", "Vamos continuar?", x=840, y=210, w=980, h=320)
    y = 600
    for k, ph in enumerate(("{{AG_NOME}}", "{{AG_SITE}}", "{{AG_EMAIL}}"), 1):
        g = f"ag{k}"
        caixa(s, i, f"en{k}_dt", OV, 840, y + 12, 24, 24, fill=BLUE, grupo=g)
        texto(s, i, f"en{k}_tx", 890, y, 900, 50, ph, 24, 700, INK, ancora="MIDDLE", grupo=g)
        y += 80
    texto(s, i, "en_logo", W - MX - 150, 900, 150, 130, "M", 120, 800, LOGO, "END")


SLIDES = [("cover", s_cover), ("kpis", s_kpis), ("comp", s_comp), ("bars", s_bars), ("rank", s_rank),
          ("cri", s_cri), ("apr", s_apr), ("prox", s_prox), ("end", s_end)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--logo-png")
    a = ap.parse_args()
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(1920 * PX), Emu(1080 * PX)
    for i, (tipo, fn) in enumerate(SLIDES):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        fundo(s)
        fn(s, i, a.logo_png)
    prs.save(a.out)
    man = Path(a.out).with_suffix(".manifest.json")
    man.write_text(json.dumps({"slides": [t for t, _ in SLIDES], "elementos": MANIFESTO, "barra": BAR}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok: {a.out} ({len(prs.slides)} slides, {len(MANIFESTO)} elementos) e {man.name}")


if __name__ == "__main__":
    main()
