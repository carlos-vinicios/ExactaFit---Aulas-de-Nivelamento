"""A aplicação FastAPI: junta as rotas de cada recurso.

    uvicorn secretaria.api.app:app --reload

Nos testes (Aula 12), o TestClient usa este mesmo objeto app, sem servidor.
"""

from fastapi import FastAPI

from . import erros
from .rotas import alunos, cursos, turmas

app = FastAPI(title="API da secretaria", version="1.0")
app.include_router(alunos.rotas)
app.include_router(turmas.rotas)
app.include_router(cursos.rotas)
erros.registrar(app)


@app.get("/saude")
def saude() -> dict[str, str]:
    """Responde se a API está no ar."""
    return {"status": "ok"}
