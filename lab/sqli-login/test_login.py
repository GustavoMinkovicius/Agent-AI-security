"""
Testes do laboratório, incluindo um teste de segurança.

Rode com:  python -m pytest -v

Antes da correção, o teste `test_sql_injection_nao_burla_o_login` FALHA:
é a prova automatizada de que o SQL Injection existe.
Depois da consulta parametrizada, todos os testes devem passar.
"""

import pytest

import app as lab


@pytest.fixture
def cliente(tmp_path):
    lab.app.config["DB_PATH"] = str(tmp_path / "teste.db")
    lab.app.config["LOG_PATH"] = str(tmp_path / "logs" / "auth.log")
    lab.app.config["TESTING"] = True
    lab.criar_banco()
    with lab.app.test_client() as cliente:
        yield cliente


def entrar(cliente, usuario, senha):
    return cliente.post("/login", data={"username": usuario, "password": senha})


def test_login_valido_entra(cliente):
    resposta = entrar(cliente, "ana", "ana@2026")
    assert resposta.status_code == 200
    assert "Bem-vindo, ana!" in resposta.get_data(as_text=True)


def test_senha_errada_nao_entra(cliente):
    resposta = entrar(cliente, "ana", "senha-errada")
    assert resposta.status_code == 401


def test_sql_injection_nao_burla_o_login(cliente):
    """Teste de segurança: um texto que altera a consulta não pode autenticar."""
    resposta = entrar(cliente, "admin' --", "qualquer-coisa")
    assert resposta.status_code == 401
    assert "Bem-vindo" not in resposta.get_data(as_text=True)


def test_log_registra_sem_senha(cliente):
    entrar(cliente, "ana", "senha-secreta-de-teste")
    with open(lab.app.config["LOG_PATH"], encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
    assert 'user="ana" result=failure' in conteudo
    assert "senha-secreta-de-teste" not in conteudo
