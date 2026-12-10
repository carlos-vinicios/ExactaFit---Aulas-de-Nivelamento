"""A aplicação FastAPI: junta as rotas de cada recurso.

    uvicorn secretaria.api.app:app --reload --no-access-log

O --no-access-log desliga o log de acesso do uvicorn: o da secretaria (acesso.py) já faz isso,
com mais informação. Nos testes, o TestClient usa este mesmo objeto app, sem servidor.
"""

from fastapi import FastAPI

from secretaria import logs

from . import erros
from .acesso import registrar_acesso
from .rotas import alunos, cursos, turmas

logs.configurar()

app = FastAPI(title="API da secretaria", version="1.0")
app.include_router(alunos.rotas)
app.include_router(turmas.rotas)
app.include_router(cursos.rotas)
app.middleware("http")(registrar_acesso)
erros.registrar(app)


@app.get("/saude")
def saude() -> dict[str, str]:
    """Responde se a API está no ar."""
    return {"status": "ok"}
