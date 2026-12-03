"""Teste de carga da API da secretaria com o Locust (Aula 12).

Com a API no ar num terminal (uvicorn secretaria.api.app:app), rode noutro, na pasta M8:

    pip install locust
    locust -f ferramentas/carga.py --headless -u 50 -r 10 -t 30s --host http://127.0.0.1:8000

-u: quantos usuários simulados; -r: quantos entram por segundo; -t: quanto tempo dura.
Os usuários só fazem leituras, para não mudar o banco.
"""

from locust import HttpUser, between, task


class UsuarioDaSecretaria(HttpUser):
    # cada usuário espera entre 0,5 e 1,5 s entre um pedido e o seguinte
    wait_time = between(0.5, 1.5)

    @task(3)
    def boletim(self) -> None:
        self.client.get("/alunos/2025001/boletim")

    @task(1)
    def relatorio_da_turma(self) -> None:
        self.client.get("/turmas/CC201/2026.1")
