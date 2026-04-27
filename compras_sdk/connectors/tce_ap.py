import httpx

BASE_URL = "https://app.tce.ap.gov.br/api"


async def buscar_licitacoes(pagina: int = 1, limite: int = 10):
    url = f"{BASE_URL}/licitacoes"

    params = {
        "pagination": "true",
        "paginate": limite,
        "page": pagina
    }

    async with httpx.AsyncClient(timeout=60, follow_redirects=True, verify=False) as client:
        resposta = await client.get(url, params=params)

        if resposta.status_code != 200:
            return {
                "erro": "TCE/AP não respondeu corretamente",
                "status": resposta.status_code,
                "mensagem": resposta.text[:1000]
            }

        return resposta.json()