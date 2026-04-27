from pydantic import BaseModel
from typing import Optional, Any


class ResultadoBusca(BaseModel):
    fonte: str
    tipo: str
    titulo: str
    data: Optional[str] = None
    orgao: Optional[str] = None
    url: Optional[str] = None
    dados_originais: Any