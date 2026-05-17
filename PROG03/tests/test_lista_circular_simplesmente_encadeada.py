"""Testes para ListaCircularSimplesmenteEncadeada."""
from __future__ import annotations

import pytest

from prog03.domain.erros import ListaVaziaError, PosicaoInvalidaError, ValorNaoEncontradoError
from prog03.domain.lista_circular_simplesmente_encadeada import (
    ListaCircularSimplesmenteEncadeada,
)


@pytest.fixture
def lista() -> ListaCircularSimplesmenteEncadeada:
    return ListaCircularSimplesmenteEncadeada()


# ── Estado inicial ───────────────────────────────────────────────────────────

def test_inicia_vazia(lista):
    assert lista.esta_vazia()
    assert lista.tamanho == 0
    assert lista.para_lista() == []


# ── Inserção ─────────────────────────────────────────────────────────────────

def test_inserir_primeiro_elemento(lista):
    lista.inserir(10)
    assert lista.tamanho == 1
    assert not lista.esta_vazia()
    assert lista.para_lista() == [10]


def test_inserir_varios_em_ordem(lista):
    for v in (1, 2, 3):
        lista.inserir(v)
    assert lista.para_lista() == [1, 2, 3]


def test_circularidade_interno(lista):
    """O ultimo no deve apontar de volta para o primeiro."""
    lista.inserir(5)
    lista.inserir(10)
    lista.inserir(15)
    # O para_lista percorre exatamente tamanho nos sem travar.
    assert lista.para_lista() == [5, 10, 15]


# ── remover_inicio ────────────────────────────────────────────────────────────

def test_remover_inicio_unico(lista):
    lista.inserir(42)
    assert lista.remover_inicio() == 42
    assert lista.esta_vazia()


def test_remover_inicio_varios(lista):
    for v in (1, 2, 3):
        lista.inserir(v)
    assert lista.remover_inicio() == 1
    assert lista.para_lista() == [2, 3]


def test_remover_inicio_lista_vazia(lista):
    with pytest.raises(ListaVaziaError):
        lista.remover_inicio()


# ── remover_fim ───────────────────────────────────────────────────────────────

def test_remover_fim_unico(lista):
    lista.inserir(7)
    assert lista.remover_fim() == 7
    assert lista.esta_vazia()


def test_remover_fim_varios(lista):
    for v in (1, 2, 3):
        lista.inserir(v)
    assert lista.remover_fim() == 3
    assert lista.para_lista() == [1, 2]


def test_remover_fim_dois_elementos(lista):
    lista.inserir(4)
    lista.inserir(8)
    assert lista.remover_fim() == 8
    assert lista.para_lista() == [4]


def test_remover_fim_lista_vazia(lista):
    with pytest.raises(ListaVaziaError):
        lista.remover_fim()


# ── remover_valor ─────────────────────────────────────────────────────────────

def test_remover_valor_inicio(lista):
    for v in (1, 2, 3):
        lista.inserir(v)
    lista.remover_valor(1)
    assert lista.para_lista() == [2, 3]


def test_remover_valor_meio(lista):
    for v in (1, 2, 3):
        lista.inserir(v)
    lista.remover_valor(2)
    assert lista.para_lista() == [1, 3]


def test_remover_valor_fim(lista):
    for v in (1, 2, 3):
        lista.inserir(v)
    lista.remover_valor(3)
    assert lista.para_lista() == [1, 2]


def test_remover_valor_inexistente(lista):
    lista.inserir(5)
    with pytest.raises(ValorNaoEncontradoError):
        lista.remover_valor(99)


def test_remover_valor_lista_vazia(lista):
    with pytest.raises(ListaVaziaError):
        lista.remover_valor(1)


# ── alterar_em ───────────────────────────────────────────────────────────────

def test_alterar_em_retorna_antigo(lista):
    lista.inserir(10)
    lista.inserir(20)
    antigo = lista.alterar_em(2, 99)
    assert antigo == 20
    assert lista.para_lista() == [10, 99]


def test_alterar_em_posicao_invalida(lista):
    lista.inserir(1)
    with pytest.raises(PosicaoInvalidaError):
        lista.alterar_em(5, 0)


# ── buscar ────────────────────────────────────────────────────────────────────

def test_buscar_encontrado(lista):
    for v in (10, 20, 30):
        lista.inserir(v)
    assert lista.buscar(20) == 2


def test_buscar_nao_encontrado(lista):
    lista.inserir(1)
    assert lista.buscar(999) is None


def test_buscar_lista_vazia(lista):
    assert lista.buscar(5) is None


# ── Operações combinadas ──────────────────────────────────────────────────────

def test_esvaziar_e_repovoar(lista):
    lista.inserir(1)
    lista.inserir(2)
    lista.remover_inicio()
    lista.remover_inicio()
    assert lista.esta_vazia()
    lista.inserir(3)
    assert lista.para_lista() == [3]


def test_circularidade_apos_multiplas_remocoes(lista):
    for v in (1, 2, 3, 4, 5):
        lista.inserir(v)
    lista.remover_inicio()
    lista.remover_fim()
    lista.remover_valor(3)
    assert lista.para_lista() == [2, 4]
    assert lista.tamanho == 2
