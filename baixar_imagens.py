import json
import os
import urllib.request
from urllib.parse import urlparse, unquote

def baixar(url, pasta, nome):
    if not url or not url.startswith("http"):
        return

    extensao = os.path.splitext(urlparse(url).path)[1]
    if not extensao:
        extensao = ".jpg"

    destino = os.path.join(pasta, nome + extensao)

    if os.path.exists(destino):
        print("Já existe:", destino)
        return

    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=30) as resposta:
            dados = resposta.read()

        with open(destino, "wb") as arquivo:
            arquivo.write(dados)

        print("Baixado:", destino, f"({len(dados)//1024} KB)")

    except Exception as erro:
        print("ERRO:", nome, erro)


with open("products.json", encoding="utf-8") as f:
    produtos = json.load(f)

print("\n===== IMAGENS DOS CURSOS =====")

for i, produto in enumerate(produtos):
    nome = produto.get("name", produto.get("title", f"curso-{i}"))
    slug = produto.get("slug", f"curso-{i}")

    def procurar(obj):
        if isinstance(obj, dict):
            for chave, valor in obj.items():
                if chave in ("picture", "picture_mobile") and isinstance(valor, str):
                    baixar(valor, "imagens/cursos", slug + "-" + chave)
                elif isinstance(valor, (dict, list)):
                    procurar(valor)

        elif isinstance(obj, list):
            for item in obj:
                procurar(item)

    print("\nCurso:", nome)
    procurar(produto)


with open("banners.json", encoding="utf-8") as f:
    banners = json.load(f)

print("\n===== BANNERS =====")

for i, banner in enumerate(banners):
    cover = banner.get("cover", {})

    baixar(
        cover.get("url"),
        "imagens/banners",
        f"banner-{i}-desktop"
    )

    baixar(
        cover.get("mobile_url"),
        "imagens/banners",
        f"banner-{i}-mobile"
    )

print("\nConcluído.")
