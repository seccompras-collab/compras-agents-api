import csv
import io
import httpx

BASE_JURISPRUDENCIA = "https://sites.tcu.gov.br/dados-abertos/jurisprudencia/arquivos"
BASE_INIDONEOS = "https://sites.tcu.gov.br/dados-abertos/inidoneos-irregulares/arquivos"


async def baixar_csv(url: str):
    async with httpx.AsyncClient(timeout=120, follow_redirects=True) as client:
        resposta = await client.get(url)
        resposta.raise_for_status()
        texto = resposta.text

    leitor = csv.DictReader(io.StringIO(texto), delimiter="|")
    return list(leitor)


async def buscar_boletim_licitacoes_contratos():
    url = f"{BASE_JURISPRUDENCIA}/boletim-informativo-lc/boletim-informativo-lc.csv"
    return await baixar_csv(url)


async def buscar_boletim_jurisprudencia():
    url = f"{BASE_JURISPRUDENCIA}/boletim-jurisprudencia/boletim-jurisprudencia.csv"
    return await baixar_csv(url)


async def buscar_acordaos_ano(ano: int):
    url = f"{BASE_JURISPRUDENCIA}/acordao-completo/acordao-completo-{ano}.csv"
    return await baixar_csv(url)


async def buscar_inidoneos():
    url = f"{BASE_INIDONEOS}/licitantes-inidoneos/licitantes-inidoneos.csv"
    return await baixar_csv(url)


async def buscar_inabilitados():
    url = f"{BASE_INIDONEOS}/inabilitados/inabilitados.csv"
    return await baixar_csv(url)


async def buscar_contas_irregulares():
    url = f"{BASE_INIDONEOS}/contas-irregulares/contas-irregulares.csv"
    return await baixar_csv(url)