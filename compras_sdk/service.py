from compras_sdk.models import ResultadoBusca
from compras_sdk.connectors import pncp, lexml, tcu, tce_ap, pge_ap


async def buscar_licitacoes(data_inicial: str, data_final: str):
    dados = await pncp.buscar_contratacoes_publicadas(
        data_inicial=data_inicial,
        data_final=data_final
    )

    resultados = []

    for item in dados.get("data", []):
        resultados.append(
            ResultadoBusca(
                fonte="PNCP",
                tipo="contratacao",
                titulo=item.get("objetoCompra", "Sem título"),
                data=item.get("dataPublicacaoPncp"),
                orgao=item.get("orgaoEntidade", {}).get("razaoSocial"),
                url=item.get("linkSistemaOrigem"),
                dados_originais=item
            )
        )

    return resultados


async def buscar_normas_lexml(termo: str):
    xml = await lexml.buscar_normas(termo)

    return {
        "fonte": "LexML",
        "tipo": "norma",
        "termo": termo,
        "resultado_xml": xml
    }


async def buscar_normas_tcu():
    dados = await tcu.buscar_atos_normativos()

    resultados = []

    for item in dados:
        resultados.append(
            ResultadoBusca(
                fonte="TCU",
                tipo="ato_normativo",
                titulo=item.get("titulo", "Sem título"),
                data=item.get("dataExpedicao"),
                url=item.get("urlArquivo") or item.get("textoDocumento"),
                dados_originais=item
            )
        )

    return resultados


async def buscar_jurisprudencia_tcu(inicio: int = 0, quantidade: int = 10):
    dados = await tcu.buscar_acordaos(inicio=inicio, quantidade=quantidade)

    resultados = []

    for item in dados:
        resultados.append(
            ResultadoBusca(
                fonte="TCU",
                tipo="acordao",
                titulo=item.get("titulo", "Acórdão TCU"),
                data=item.get("dataSessao"),
                url=item.get("urlAcordao") or item.get("urlArquivoPDF"),
                dados_originais=item
            )
        )

    return resultados
async def buscar_tcu_licitacoes_contratos(termo: str | None = None, limite: int = 20):
    dados = await tcu.buscar_boletim_licitacoes_contratos()

    resultados = []

    for item in dados:
        texto = " ".join(str(valor) for valor in item.values()).lower()

        if termo and termo.lower() not in texto:
            continue

        resultados.append({
            "fonte": "TCU",
            "tipo": "jurisprudencia_licitacoes_contratos",
            "dados_originais": item
        })

        if len(resultados) >= limite:
            break

    return resultados


async def buscar_tcu_acordaos_ano(ano: int, termo: str | None = None, limite: int = 20):
    dados = await tcu.buscar_acordaos_ano(ano)

    resultados = []

    for item in dados:
        texto = " ".join(str(valor) for valor in item.values()).lower()

        if termo and termo.lower() not in texto:
            continue

        resultados.append({
            "fonte": "TCU",
            "tipo": "acordao",
            "ano": ano,
            "dados_originais": item
        })

        if len(resultados) >= limite:
            break

    return resultados


async def buscar_tcu_inidoneos(termo: str | None = None, limite: int = 20):
    dados = await tcu.buscar_inidoneos()

    resultados = []

    for item in dados:
        texto = " ".join(str(valor) for valor in item.values()).lower()

        if termo and termo.lower() not in texto:
            continue

        resultados.append({
            "fonte": "TCU",
            "tipo": "licitante_inidoneo",
            "dados_originais": item
        })

        if len(resultados) >= limite:
            break

    return resultados


async def busca_geral(
    termo: str,
    data_inicial: str | None = None,
    data_final: str | None = None,
    ano_tcu: int = 2026,
    limite: int = 10
):
    resultados = {
    "termo": termo,
    "pncp": [],
    "tcu_licitacoes_contratos": [],
    "tcu_acordaos": [],
    "tcu_inidoneos": [],
    "lexml": None,
    "pge_listas_verificacao": [],
    "pge_pareceres_referenciais": []
}


    if data_inicial and data_final:
        try:
            licitacoes = await buscar_licitacoes(data_inicial, data_final)

            resultados["pncp"] = [
                item.model_dump() if hasattr(item, "model_dump") else item
                for item in licitacoes
                if termo.lower() in str(item).lower()
            ][:limite]

        except Exception as erro:
            resultados["pncp"] = {
                "erro": str(erro)
            }

    try:
        resultados["tcu_licitacoes_contratos"] = await buscar_tcu_licitacoes_contratos(
            termo=termo,
            limite=limite
        )
    except Exception as erro:
        resultados["tcu_licitacoes_contratos"] = {
            "erro": str(erro)
        }

    try:
        resultados["tcu_acordaos"] = await buscar_tcu_acordaos_ano(
            ano=ano_tcu,
            termo=termo,
            limite=limite
        )
    except Exception as erro:
        resultados["tcu_acordaos"] = {
            "erro": str(erro)
        }

    try:
        resultados["tcu_inidoneos"] = await buscar_tcu_inidoneos(
            termo=termo,
            limite=limite
        )
    except Exception as erro:
        resultados["tcu_inidoneos"] = {
            "erro": str(erro)
        }

    try:
        resultados["lexml"] = await buscar_normas_lexml(termo)
    except Exception as erro:
        resultados["lexml"] = {
            "erro": str(erro)
        }

    try:
        listas_pge = await buscar_pge_ap_listas_verificacao()

        resultados["pge_listas_verificacao"] = listas_pge.get("resultados", [])[:limite]

    except Exception as erro:
        resultados["pge_listas_verificacao"] = {
            "erro": str(erro)
        }

    try:
        pareceres_pge = await buscar_pge_ap_pareceres_referenciais()

        resultados["pge_pareceres_referenciais"] = pareceres_pge.get("resultados", [])[:limite]

    except Exception as erro:
        resultados["pge_pareceres_referenciais"] = {
            "erro": str(erro)
        }

    return resultados


async def buscar_tce_ap_licitacoes(pagina: int = 1, limite: int = 10):
    dados = await tce_ap.buscar_licitacoes(
        pagina=pagina,
        limite=limite
    )

    return {
        "fonte": "TCE/AP",
        "tipo": "licitacoes",
        "pagina": pagina,
        "limite": limite,
        "dados": dados
    }


async def buscar_pge_ap_listas_verificacao():
    return await pge_ap.buscar_listas_verificacao()


async def buscar_pge_ap_pareceres_referenciais():
    return await pge_ap.buscar_pareceres_referenciais()