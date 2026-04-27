from fastapi import FastAPI
from compras_sdk.service import (
    buscar_licitacoes,
    buscar_normas_lexml,
    buscar_normas_tcu,
    buscar_jurisprudencia_tcu,
    buscar_tcu_licitacoes_contratos,
    buscar_tcu_acordaos_ano,
    buscar_tcu_inidoneos,
    busca_geral,
    buscar_tce_ap_licitacoes,
    buscar_pge_ap_listas_verificacao,
    buscar_pge_ap_pareceres_referenciais
)

app = FastAPI(title="Compras Agents SDK")


@app.get("/")
async def home():
    return {
        "mensagem": "Compras Agents SDK está funcionando"
    }


@app.get("/licitacoes")
async def licitacoes(data_inicial: str, data_final: str):
    return await buscar_licitacoes(data_inicial, data_final)


@app.get("/normas/lexml")
async def normas_lexml(termo: str):
    return await buscar_normas_lexml(termo)


@app.get("/tcu/normas")
async def normas_tcu():
    return await buscar_normas_tcu()


@app.get("/tcu/acordaos")
async def acordaos_tcu(inicio: int = 0, quantidade: int = 10):
    return await buscar_jurisprudencia_tcu(inicio, quantidade)


@app.get("/tcu/licitacoes-contratos")
async def tcu_licitacoes_contratos(termo: str | None = None, limite: int = 20):
    return await buscar_tcu_licitacoes_contratos(termo=termo, limite=limite)


@app.get("/tcu/acordaos-ano")
async def tcu_acordaos_ano(ano: int, termo: str | None = None, limite: int = 20):
    return await buscar_tcu_acordaos_ano(ano=ano, termo=termo, limite=limite)


@app.get("/tcu/inidoneos")
async def tcu_inidoneos(termo: str | None = None, limite: int = 20):
    return await buscar_tcu_inidoneos(termo=termo, limite=limite)


@app.get("/busca-geral")
async def rota_busca_geral(
    termo: str,
    data_inicial: str | None = None,
    data_final: str | None = None,
    ano_tcu: int = 2026,
    limite: int = 10
):
    return await busca_geral(
        termo=termo,
        data_inicial=data_inicial,
        data_final=data_final,
        ano_tcu=ano_tcu,
        limite=limite
    )


@app.get("/tce-ap/licitacoes")
async def tce_ap_licitacoes(pagina: int = 1, limite: int = 10):
    return await buscar_tce_ap_licitacoes(
        pagina=pagina,
        limite=limite
    )


@app.get("/pge-ap/listas-verificacao")
async def pge_ap_listas_verificacao():
    return await buscar_pge_ap_listas_verificacao()


@app.get("/pge-ap/pareceres-referenciais")
async def pge_ap_pareceres_referenciais():
    return await buscar_pge_ap_pareceres_referenciais()