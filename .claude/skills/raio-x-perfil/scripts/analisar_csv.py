#!/usr/bin/env python3
"""
Raio-X de Perfil — analisador de CSV do Viral Finder.
Uso: python analisar_csv.py <caminho.csv> [> saida.json]

Le o CSV exportado pelo Viral Finder e devolve, em JSON, todas as metricas
quantitativas que alimentam o dossie: stats gerais, top performers, padroes
de gancho, lexico, cadencia, deriva tematica e posts suspeitos de repost.

Nao inventa nada — so calcula sobre o que esta no arquivo. A leitura
qualitativa (comentarios, autoria real) e feita depois via Claude in Chrome.
"""
import sys, json, re
from collections import Counter

try:
    import pandas as pd
except ImportError:
    sys.stderr.write("pandas nao instalado. Rode: pip install pandas --break-system-packages\n")
    sys.exit(1)


def carregar(caminho):
    # Viral Finder normalmente exporta UTF-8 separado por virgula, mas
    # alguns exports vem UTF-16-LE/tab. Tenta os dois.
    for enc, sep in [("utf-8", ","), ("utf-16-le", "\t"), ("latin-1", ",")]:
        try:
            df = pd.read_csv(caminho, encoding=enc, sep=sep)
            if len(df.columns) >= 5:
                return df
        except Exception:
            continue
    raise SystemExit("Nao consegui ler o CSV em nenhum encoding conhecido.")


def num(x):
    """Converte para int seguro (None vira 0)."""
    try:
        if pd.isna(x):
            return 0
        return int(float(x))
    except Exception:
        return 0


def analisar(caminho):
    df = carregar(caminho)
    # normaliza nomes de coluna esperados
    cols = {c.lower().strip(): c for c in df.columns}
    def col(name, default=None):
        return cols.get(name, default)

    c_likes = col("likes"); c_com = col("comments"); c_views = col("views")
    c_type = col("type"); c_date = col("post_date"); c_cap = col("caption"); c_url = col("url")

    for c in [c_likes, c_com, c_views]:
        if c:
            df[c] = df[c].apply(num)
    if c_cap:
        df[c_cap] = df[c_cap].fillna("").astype(str)

    df["_eng"] = df.get(c_likes, 0) + df.get(c_com, 0)
    df["_er"] = df.apply(lambda r: (r["_eng"] / r[c_views]) if c_views and r[c_views] > 0 else None, axis=1)

    out = {}

    # ---- stats gerais ----
    out["amostra"] = {
        "total_posts": int(len(df)),
        "likes_medio": int(df[c_likes].mean()) if c_likes else None,
        "comentarios_medio": int(df[c_com].mean()) if c_com else None,
        "views_medio": int(df[c_views].mean()) if c_views else None,
        "views_mediano": int(df[c_views].median()) if c_views else None,
        "eng_rate_medio_pct": round(df["_er"].mean() * 100, 2) if df["_er"].notna().any() else None,
    }

    # ---- formato ----
    if c_type:
        vc = df[c_type].value_counts()
        total = len(df)
        out["formato"] = {str(k): {"n": int(v), "pct": round(100 * v / total)} for k, v in vc.items()}

    # ---- datas / cadencia / deriva ----
    if c_date:
        df["_dt"] = pd.to_datetime(df[c_date], errors="coerce")
        df["_mes"] = df["_dt"].dt.to_period("M").astype(str)
        cad = df.groupby("_mes").size()
        out["cadencia_mensal"] = {str(k): int(v) for k, v in cad.items() if k != "NaT"}
        out["periodo"] = {
            "inicio": str(df["_dt"].min().date()) if df["_dt"].notna().any() else None,
            "fim": str(df["_dt"].max().date()) if df["_dt"].notna().any() else None,
        }
        # melhor dia da semana por engajamento
        df["_wd"] = df["_dt"].dt.day_name()
        wd = df.groupby("_wd")["_er"].mean().sort_values(ascending=False)
        out["eng_rate_por_dia"] = {str(k): round(v * 100, 2) for k, v in wd.items() if pd.notna(v)}

    # ---- top performers ----
    def resumo_post(r):
        return {
            "url": r.get(c_url, ""),
            "views": num(r.get(c_views)) if c_views else None,
            "likes": num(r.get(c_likes)) if c_likes else None,
            "comments": num(r.get(c_com)) if c_com else None,
            "eng_rate_pct": round(r["_er"] * 100, 2) if r["_er"] is not None and pd.notna(r["_er"]) else None,
            "caption_preview": (r.get(c_cap, "")[:120].replace("\n", " ")) if c_cap else "",
        }

    if c_views:
        out["top_por_views"] = [resumo_post(r) for _, r in df.sort_values(c_views, ascending=False).head(12).iterrows()]
    if df["_er"].notna().any():
        out["top_por_engajamento"] = [resumo_post(r) for _, r in df.sort_values("_er", ascending=False).head(12).iterrows()]

    # ---- posts suspeitos de repost de terceiros ----
    # Heuristica: views muito altas mas likes desproporcionalmente baixos
    # (ferramenta captou metrica de outra pagina que marcou o perfil).
    suspeitos = []
    if c_views and c_likes:
        for _, r in df.iterrows():
            v = num(r.get(c_views)); l = num(r.get(c_likes))
            if v > 100000 and l < v * 0.005:  # menos de 0.5% de like/view
                suspeitos.append(resumo_post(r))
    out["suspeitos_repost"] = suspeitos
    out["_nota_suspeitos"] = ("Posts com views altas e likes muito baixos costumam ser reposts de "
                              "terceiros (a metrica e da outra pagina). CONFIRME a autoria via Chrome "
                              "antes de usar como benchmark do perfil.")

    # ---- padroes de gancho (primeira linha da legenda) ----
    if c_cap:
        def first_line(c):
            c = c.strip()
            return c.split("\n")[0] if c else ""
        df["_hook"] = df[c_cap].apply(first_line)

        def is_caps(h):
            letras = [ch for ch in h if ch.isalpha()]
            if len(h) < 10 or not letras:
                return False
            maiusc = sum(1 for ch in letras if ch.isupper())
            return maiusc > len(letras) * 0.6

        df["_h_caps"] = df["_hook"].apply(is_caps)
        df["_h_alerta"] = df["_hook"].str.contains(r"🚨|⚠️|URGENTE|ALERTA", regex=True)
        df["_h_pergunta"] = df["_hook"].str.contains(r"\?", regex=True)

        def er_medio(mask):
            sub = df[mask]["_er"]
            return round(sub.mean() * 100, 2) if sub.notna().any() else None

        base = round(df["_er"].mean() * 100, 2) if df["_er"].notna().any() else None
        out["padrao_gancho"] = {
            "baseline_geral_pct": base,
            "caixa_alta": {"n": int(df["_h_caps"].sum()), "eng_rate_pct": er_medio(df["_h_caps"]),
                           "exemplos": df[df["_h_caps"]].sort_values("_er", ascending=False)["_hook"].head(6).tolist()},
            "alerta_emoji": {"n": int(df["_h_alerta"].sum()), "eng_rate_pct": er_medio(df["_h_alerta"])},
            "pergunta_no_gancho": {"n": int(df["_h_pergunta"].sum()), "eng_rate_pct": er_medio(df["_h_pergunta"]),
                                   "exemplos": df[df["_h_pergunta"]].sort_values("_er", ascending=False)["_hook"].head(4).tolist()},
        }

        # CTA "comente" no corpo
        df["_cta"] = df[c_cap].str.lower().str.contains("coment")
        out["padrao_gancho"]["cta_comente_no_corpo"] = {"n": int(df["_cta"].sum()), "eng_rate_pct": er_medio(df["_cta"])}

        # ---- lexico ----
        hashtags = Counter(); mentions = Counter()
        for c in df[c_cap]:
            for h in re.findall(r"#(\w+)", c):
                hashtags[h.lower()] += 1
            for m in re.findall(r"@([\w.]+)", c):
                mentions[m.lower()] += 1
        out["hashtags_top"] = hashtags.most_common(20)
        out["mencoes_top"] = mentions.most_common(20)

        # correlacoes simples (sinal, nao prova)
        df["_clen"] = df[c_cap].str.len()
        df["_nhash"] = df[c_cap].str.count("#")
        try:
            out["correlacoes"] = {
                "tamanho_caption_x_eng_rate": round(df["_clen"].corr(df["_er"]), 3),
                "n_hashtags_x_eng_rate": round(df["_nhash"].corr(df["_er"]), 3),
                "views_x_eng_rate": round(df[c_views].corr(df["_er"]), 3) if c_views else None,
            }
        except Exception:
            pass

    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.stderr.write("Uso: python analisar_csv.py <caminho.csv>\n")
        sys.exit(1)
    resultado = analisar(sys.argv[1])
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
