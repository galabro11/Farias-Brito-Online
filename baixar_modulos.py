
import re
import os
import urllib.request
from urllib.parse import urljoin, urlparse, unquote

BASE = "https://www.fbonline.com.br/"
DEST = "_nuxt"

os.makedirs(DEST, exist_ok=True)

with open("index.html", encoding="utf-8") as f:
    html = f.read()

# Identifica módulos JavaScript referenciados no HTML.
pattern = r'''(?:src|href)=["']([^"']+\.js(?:\?[^"']*)?)["']'''

urls = set()

for match in re.findall(pattern, html):
    url = urljoin(BASE, match)
    parsed = urlparse(url)

    # Baixa somente arquivos do domínio original
    # pertencentes ao diretório público de módulos.
    if (
        parsed.scheme == "https"
        and parsed.netloc == "www.fbonline.com.br"
        and parsed.path.startswith("/_nuxt/")
    ):
        urls.add(url)

print(f"Encontrados {len(urls)} módulos.")

for url in sorted(urls):
    parsed = urlparse(url)
    filename = os.path.basename(unquote(parsed.path))
    destination = os.path.join(DEST, filename)

    if os.path.exists(destination):
        print(f"[EXISTE] {filename}")
        continue

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read()

        with open(destination, "wb") as f:
            f.write(data)

        print(f"[OK] {filename} ({len(data)} bytes)")

    except Exception as error:
        print(f"[ERRO] {filename}: {error}")

print("Download concluído.")
