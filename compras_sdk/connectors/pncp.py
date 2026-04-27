import httpx

BASE_URL = "https://pncp.gov.br/api/consulta"


async def buscar_contratacoes_publicadas(
    data_inicial: str,
    data_final: str,
    pagina: int = 1
):
    url = f"{BASE_URL}/v1/contratacoes/publicacao"

    params = {
        "dataInicial": data_inicial,
        "dataFinal": data_final,
        "pagina": pagina,
        "tamanhoPagina": 10
    }

    async with httpx.AsyncClient(timeout=240) as client:
        resposta = await client.get(url, params=params)

        # 🔵 tratamento de erro amigável
        if resposta.status_code != 200:
            return {
                "erro": "PNCP não respondeu corretamente",
                "status": resposta.status_code,
                "mensagem": resposta.text
            }

        return resposta.json()