import httpx
from bs4 import BeautifulSoup

BASE_URL = "https://pge.portal.ap.gov.br"


def classificar_documento_pge(titulo: str, url: str = ""):
    texto = f"{titulo} {url}".lower()

    if "lista" in texto and ("verificação" in texto or "verificacao" in texto):
        return "lista_verificacao"

    if "parecer" in texto and "referencial" in texto:
        return "parecer_referencial"

    if "lei" in texto or "decreto" in texto or "portaria" in texto or "instrução normativa" in texto:
        return "legislacao"

    if "manual" in texto or "cartilha" in texto:
        return "manual"

    if "modelo" in texto or "minuta" in texto:
        return "modelo"

    return "outro"


async def buscar_listas_verificacao():
    url = f"{BASE_URL}/conteudo/licitacoes/listas-de-verificacao"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }

    async with httpx.AsyncClient(
        timeout=60,
        follow_redirects=True,
        verify=False,
        headers=headers
    ) as client:
        resposta = await client.get(url)

        if resposta.status_code != 200:
            return {
                "erro": "PGE/AP não respondeu corretamente",
                "status": resposta.status_code,
                "mensagem": resposta.text[:1000]
            }

    soup = BeautifulSoup(resposta.text, "html.parser")

    resultados = []

    for link in soup.find_all("a"):
        texto = link.get_text(strip=True)
        href = link.get("href")

        if not href:
            continue

        if "lista" in texto.lower() or "verificação" in texto.lower() or "verificacao" in texto.lower():
            if href.startswith("/"):
                href = BASE_URL + href

            resultados.append({
                "titulo": texto,
                "url": href,
                "tipo": classificar_documento_pge(texto, href)
            })

    return {
        "fonte": "PGE/AP",
        "tipo": "listas_de_verificacao",
        "total": len(resultados),
        "resultados": resultados
    }


async def buscar_pareceres_referenciais():
    url = f"{BASE_URL}/publicacoes"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }

    async with httpx.AsyncClient(
        timeout=60,
        follow_redirects=True,
        verify=False,
        headers=headers
    ) as client:
        resposta = await client.get(url)

        if resposta.status_code != 200:
            return {
                "erro": "PGE/AP publicações não respondeu corretamente",
                "status": resposta.status_code,
                "mensagem": resposta.text[:1000]
            }

    soup = BeautifulSoup(resposta.text, "html.parser")

    resultados = []

    for elemento in soup.find_all(["a", "li", "p", "div"]):
        texto = elemento.get_text(" ", strip=True)
        texto_lower = texto.lower()

        if "parecer" in texto_lower and "referencial" in texto_lower:
            link = elemento.find("a")

            if link:
                href = link.get("href")
            else:
                href = None

            if href and href.startswith("/"):
                href = BASE_URL + href

            resultados.append({
                "titulo": texto,
                "url": href,
                "tipo": classificar_documento_pge(texto, href or "")
            })

    return {
        "fonte": "PGE/AP",
        "tipo": "pareceres_referenciais",
        "total": len(resultados),
        "resultados": resultados
    }