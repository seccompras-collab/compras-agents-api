import httpx

BASE_URL = "https://www.lexml.gov.br/busca/search"


async def buscar_normas(termo: str, max_records: int = 10):
    params = {
        "q": termo
    }

    async with httpx.AsyncClient(timeout=60, follow_redirects=True) as client:
        resposta = await client.get(BASE_URL, params=params)

        if resposta.status_code != 200:
            return {
                "erro": "LexML não respondeu corretamente",
                "status": resposta.status_code,
                "mensagem": resposta.text[:1000]
            }

        return {
            "fonte": "LexML",
            "tipo": "busca_normativa",
            "termo": termo,
            "formato": "html",
            "resultado_bruto": resposta.text[:5000]
        }