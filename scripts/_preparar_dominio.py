# -*- coding: utf-8 -*-
"""
Prepara o site para o dominio proprio (SEM o CNAME, que so entra depois do DNS):

1. troca https://bimbord.github.io/projeto_ser_sagi/ -> https://sersagi.org.br/
   (JSON-LD de breadcrumb, canonical, url)
2. adiciona <link rel="canonical"> em cada pagina que ainda nao tem
3. gera sitemap.xml com as 34 paginas
4. gera robots.txt apontando o sitemap
"""
import os
import re
import glob

RAIZ = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(RAIZ)  # sobe de scripts/ para a raiz do site
DOMINIO = "https://sersagi.org.br"
ANTIGO = "https://bimbord.github.io/projeto_ser_sagi"

print("raiz:", RAIZ)
paginas = sorted(glob.glob(os.path.join(RAIZ, "*.html")))
print(f"paginas HTML: {len(paginas)}\n")

# ---------- 1 + 2: ajustar cada pagina ----------
trocas = 0
canonicals_novos = 0
for caminho in paginas:
    nome = os.path.basename(caminho)
    with open(caminho, encoding="utf-8") as f:
        html = f.read()
    original = html

    # 1) troca o dominio antigo
    antes = html.count(ANTIGO)
    if antes:
        html = html.replace(ANTIGO + "/", DOMINIO + "/").replace(ANTIGO, DOMINIO)
        trocas += antes

    # 2) canonical (se nao existir)
    if 'rel="canonical"' not in html:
        url_pagina = f"{DOMINIO}/" if nome == "index.html" else f"{DOMINIO}/{nome}"
        tag = f'  <link rel="canonical" href="{url_pagina}" />\n'
        # insere antes de </head>
        html = html.replace("</head>", tag + "</head>", 1)
        canonicals_novos += 1

    if html != original:
        with open(caminho, "w", encoding="utf-8", newline="") as f:
            f.write(html)

print(f"✅ referencias ao dominio antigo trocadas: {trocas}")
print(f"✅ canonicals adicionados: {canonicals_novos}")

# ---------- 3: sitemap ----------
prioridades = {
    "index.html": ("1.0", "weekly"),
    "acoes.html": ("0.9", "weekly"),
    "como-ajudar.html": ("0.9", "monthly"),
    "joia-da-coroa.html": ("0.9", "monthly"),
    "quem-somos.html": ("0.8", "monthly"),
    "acervo.html": ("0.8", "weekly"),
    "saude.html": ("0.8", "monthly"),
    "esporte.html": ("0.8", "monthly"),
    "educacao.html": ("0.8", "monthly"),
    "cultura.html": ("0.8", "monthly"),
    "preservacao-ambiental.html": ("0.8", "monthly"),
    "depoimentos.html": ("0.7", "monthly"),
    "contato.html": ("0.7", "monthly"),
    "transparencia.html": ("0.6", "monthly"),
}
linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for caminho in paginas:
    nome = os.path.basename(caminho)
    if nome.startswith("acervo-"):
        prio, freq = "0.5", "weekly"
    else:
        prio, freq = prioridades.get(nome, ("0.6", "monthly"))
    loc = f"{DOMINIO}/" if nome == "index.html" else f"{DOMINIO}/{nome}"
    linhas.append("  <url>")
    linhas.append(f"    <loc>{loc}</loc>")
    linhas.append(f"    <changefreq>{freq}</changefreq>")
    linhas.append(f"    <priority>{prio}</priority>")
    linhas.append("  </url>")
linhas.append("</urlset>")
with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(linhas) + "\n")
print(f"✅ sitemap.xml criado com {len(paginas)} URLs")

# ---------- 4: robots ----------
robots = f"""User-agent: *
Allow: /

Sitemap: {DOMINIO}/sitemap.xml
"""
with open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(robots)
print("✅ robots.txt criado")

# ---------- conferencia ----------
print("\n--- conferencia ---")
restou = 0
for caminho in paginas:
    with open(caminho, encoding="utf-8") as f:
        if "bimbord.github.io" in f.read():
            restou += 1
            print("   ainda cita o antigo:", os.path.basename(caminho))
print(f"   paginas ainda citando bimbord.github.io: {restou}")
marca_canonical = 'rel="canonical"'
com_canonical = sum(1 for c in paginas if marca_canonical in open(c, encoding="utf-8").read())
print(f"   paginas com canonical: {com_canonical}/{len(paginas)}")
print("\n(lempbrete: o CNAME do GitHub Pages entra so DEPOIS que o DNS resolver)")
