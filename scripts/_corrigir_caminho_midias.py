# -*- coding: utf-8 -*-
"""
Corrige o caminho-base da pasta de mídias nos scripts.

A pasta mudou de:
    G:/Meu Drive/PROJETOS/Projeto SER Sagi/Instituto SER Sagi - PARA O SITE
para:
    G:/Meu Drive/PROJETOS/Projeto SER Sagi/Instituto SER Sagi - PARA O SITE

Trata as duas formas (barra normal e contrabarra) e remove o __pycache__ antigo.
"""
import os
import shutil

RAIZ = os.path.dirname(os.path.abspath(__file__))
ANTIGO = r"Meu Drive/PROJETOS/Projeto SER Sagi/Instituto SER Sagi - PARA O SITE"
NOVO = r"Meu Drive/PROJETOS/Projeto SER Sagi/Instituto SER Sagi - PARA O SITE"
ANTIGO_BS = ANTIGO.replace("/", "\\")
NOVO_BS = NOVO.replace("/", "\\")

alterados = []
for arquivo in sorted(os.listdir(RAIZ)):
    if not arquivo.endswith(".py"):
        continue
    caminho = os.path.join(RAIZ, arquivo)
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    original = texto
    texto = texto.replace(ANTIGO, NOVO).replace(ANTIGO_BS, NOVO_BS)
    if texto != original:
        with open(caminho, "w", encoding="utf-8", newline="") as f:
            f.write(texto)
        alterados.append(arquivo)

print(f"✅ {len(alterados)} script(s) corrigido(s):")
for a in alterados:
    print(f"   • {a}")

# limpa o cache antigo (compilado com os caminhos velhos)
cache = os.path.join(RAIZ, "__pycache__")
if os.path.isdir(cache):
    shutil.rmtree(cache, ignore_errors=True)
    print("\n🗑️  __pycache__ antigo removido (será recriado ao rodar)")

# confere se sobrou algum caminho velho
sobrou = []
for arquivo in sorted(os.listdir(RAIZ)):
    if not arquivo.endswith(".py"):
        continue
    with open(os.path.join(RAIZ, arquivo), encoding="utf-8") as f:
        if ANTIGO in f.read():
            sobrou.append(arquivo)
print("\nverificação final:", "✅ nenhum caminho antigo" if not sobrou else f"⚠️ sobrou em {sobrou}")
