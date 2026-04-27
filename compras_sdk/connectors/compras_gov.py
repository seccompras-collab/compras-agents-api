import httpx

BASE_URL = "https://dadosabertos.compras.gov.br"


async def consultar_endpoint(path: str, params: dict | None = None):
    async with httpx.AsyncClient(timeout=30) as client:
        resposta = await client.get(
            f"{BASE_URL}{path}",
            params=params
        )
        resposta.raise_for_status()
        return resposta.json()