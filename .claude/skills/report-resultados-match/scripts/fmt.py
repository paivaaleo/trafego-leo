"""Cálculos e formatação pt-BR compartilhados pelo conferidor e pelo montador.

Regra de ouro: todo número que aparece no deck sai daqui, calculado a partir dos
valores brutos do report.json. Nada digitado à mão (é assim que relatório sai errado).
"""
import math

# metrica -> (rótulo, tipo, bom_quando)
METRICAS = {
    "gasto": ("Investimento", "dinheiro", "neutro"),
    "resultados": ("Resultados", "inteiro", "maior"),
    "receita": ("Receita gerada", "dinheiro", "maior"),
    "roas": ("Retorno (ROAS)", "razao", "maior"),
    "custo_por_resultado": ("Custo por resultado", "dinheiro2", "menor"),
    "ticket": ("Ticket médio", "dinheiro2", "maior"),
    "alcance": ("Pessoas alcançadas", "inteiro", "maior"),
    "impressoes": ("Impressões", "inteiro", "maior"),
    "cliques": ("Cliques no link", "inteiro", "maior"),
    "ctr": ("Taxa de cliques", "percentual", "maior"),
    "cpc": ("Custo por clique", "dinheiro2", "menor"),
}


# métricas que o deck mostra por padrão (conferidor e montador usam as mesmas listas)
DESTAQUES_PADRAO = ["resultados", "receita", "custo_por_resultado", "alcance", "roas", "cliques"]
COMPARATIVO_PADRAO = ["resultados", "receita", "roas", "custo_por_resultado", "alcance", "cliques", "gasto"]


def derivadas(bruto):
    """bruto: dict com gasto, resultados, receita, alcance, cliques, impressoes (o que houver)."""
    d = dict(bruto)
    g, r, v = bruto.get("gasto"), bruto.get("resultados"), bruto.get("receita")
    if g is not None and r:
        d["custo_por_resultado"] = g / r
    if v is not None and g:
        d["roas"] = v / g
    if v is not None and r:
        d["ticket"] = v / r
    if bruto.get("cliques") is not None and bruto.get("impressoes"):
        d["ctr"] = bruto["cliques"] / bruto["impressoes"] * 100
    if g is not None and bruto.get("cliques"):
        d["cpc"] = g / bruto["cliques"]
    return d


def variacao(antes, depois):
    """Variação percentual. None quando não há base de comparação (antes zero ou ausente)."""
    if antes in (None, 0) or depois is None:
        return None
    return (depois - antes) / abs(antes) * 100


def avaliacao(chave, antes, depois):
    """'melhor', 'pior', 'igual' ou 'neutro' conforme o sentido bom da métrica."""
    bom = METRICAS.get(chave, ("", "", "neutro"))[2]
    if bom == "neutro" or antes is None or depois is None:
        return "neutro"
    if antes and abs(depois - antes) / abs(antes) < 0.01:
        return "igual"  # variação menor que 1% conta como estável
    subiu = depois > antes
    return "melhor" if (subiu and bom == "maior") or (not subiu and bom == "menor") else "pior"


def _milhar(n, casas=0):
    s = f"{n:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def fmt(chave, valor, compacto=False):
    if valor is None:
        return "—"
    tipo = METRICAS.get(chave, ("", "inteiro", ""))[1]
    if tipo == "dinheiro":
        if compacto and abs(valor) >= 10000:
            return "R$ " + _milhar(valor / 1000, 1) + " mil"
        return "R$ " + _milhar(valor, 0 if abs(valor) >= 1000 else 2)
    if tipo == "dinheiro2":
        return "R$ " + _milhar(valor, 2)
    if tipo == "razao":
        return _milhar(valor, 2) + "x"
    if tipo == "percentual":
        return _milhar(valor, 2) + "%"
    if compacto and abs(valor) >= 100000:
        return _milhar(valor / 1000, 0) + " mil"
    return _milhar(valor, 0)


def fmt_var(v):
    if v is None:
        return "novo"
    sinal = "+" if v > 0 else ("−" if v < 0 else "")
    return f"{sinal}{_milhar(abs(v), 0 if abs(v) >= 10 else 1)}%"


def delta_txt(chave, antes, depois):
    """(texto, tom) da variação: seta sem sinal duplicado, 'estável' abaixo de 1%. tom: 'bom' ou 'neutro'."""
    v, av = variacao(antes, depois), avaliacao(chave, antes, depois)
    if v is None:
        return "novo", "bom"
    if av == "igual" or abs(v) < 1:
        return "= estável", "bom"
    seta = "▲ " if v > 0 else "▼ "
    tom = "bom" if av == "melhor" or (av == "neutro" and v > 0) else "neutro"
    return seta + fmt_var(abs(v)).lstrip("+−"), tom
