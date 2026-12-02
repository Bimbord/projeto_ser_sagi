# -*- coding: utf-8 -*-
"""
Coloca "Site em construcao" no titulo de todas as paginas.
Fica como PREFIXO, para aparecer na aba do navegador mesmo quando o titulo
for cortado. Idempotente (nao duplica se rodar de novo).
"""
import glob
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARCA = "Site em constru\u00e7\u00e3o"
PREFIXO = "\U0001F6A7 " + MARCA + " | "

paginas = sorted(glob.glob(os.path.join(RAIZ, "*.html")))
alteradas = 0

for caminho in paginas:
    with open(caminho, encoding="utf-8") as f:
        html = f.read()

    if PREFIXO.strip() in html or MARCA in html.split("</title>")[0]:
        continue  # ja aplicado

    m = re.search(r"<title>(.*?)</title>", html, re.S)
    if not m:
        print(f"  ⚠️ sem <title>: {os.path.basename(caminho)}")
        continue

    titulo_antigo = m.group(1).strip()
    titulo_novo = PREFIXO + titulo_antigo
    html = html.replace(m.group(0), f"<title>{titulo_novo}</title>", 1)

    with open(caminho, "w", encoding="utf-8", newline="") as f:
        f.write(html)
    alteradas += 1

print(f"✅ {alteradas} pagina(s) alterada(s) de {len(paginas)}")

# conferencia
print("\n--- conferencia (titulos) ---")
ok = 0
for caminho in paginas:
    with open(caminho, encoding="utf-8") as f:
        html = f.read()
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    t = m.group(1).strip() if m else "(sem titulo)"
    if MARCA in t:
        ok += 1
    print(f"  {'✅' if MARCA in t else '❌'} {os.path.basename(caminho):32} {t[:78]}")
print(f"\n{ok}/{len(paginas)} com a marca")
