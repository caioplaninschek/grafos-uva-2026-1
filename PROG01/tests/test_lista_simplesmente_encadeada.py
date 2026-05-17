"""Testes da estrutura de domínio — Lista Simplesmente Encadeada."""
from __future__ import annotations

import pytest

from prog01.domain.erros import ListaVaziaError, PosicaoInvalidaError
from prog01.domain.lista_simplesmente_encadeada import ListaSimplesmenteEncadeada


@pytest.fixture
def lista() -> ListaSimplesmenteEncadeada:
    return ListaSimplesmenteEncadeada()


def test_lista_nova_esta_vazia(lista: ListaSimplesmenteEncadeada) -> None:
    assert lista.esta_vazia()
    assert lista.tamanho == 0
    assert lista.para_lista() == []


def test_inserir_inicio(lista: ListaSimplesmenteEncadeada) -> None:
    lista.inserir_inicio(1)
    lista.inserir_inicio(2)
    assert lista.para_lista() == [2, 1]
    assert lista.tamanho == 2


def test_inserir_fim(lista: ListaSimplesmenteEncadeada) -> None:
    lista.inserir_fim(1)
    lista.inserir_fim(2)
    assert lista.para_lista() == [1, 2]


def test_inserir_em_posicao_intermediaria(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (10, 20, 30):
        lista.inserir_fim(valor)
    lista.inserir_em(99, 2)
    assert lista.para_lista() == [10, 99, 20, 30]


def test_inserir_em_primeira_e_ultima_posicao(
    lista: ListaSimplesmenteEncadeada,
) -> None:
    lista.inserir_fim(1)
    lista.inserir_em(0, 1)  # nova cabeça
    lista.inserir_em(2, 3)  # novo fim
    assert lista.para_lista() == [0, 1, 2]


def test_inserir_em_posicao_invalida(lista: ListaSimplesmenteEncadeada) -> None:
    with pytest.raises(PosicaoInvalidaError):
        lista.inserir_em(1, 5)
    with pytest.raises(PosicaoInvalidaError):
        lista.inserir_em(1, 0)


def test_remover_inicio(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (1, 2, 3):
        lista.inserir_fim(valor)
    assert lista.remover_inicio() == 1
    assert lista.para_lista() == [2, 3]


def test_remover_fim(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (1, 2, 3):
        lista.inserir_fim(valor)
    assert lista.remover_fim() == 3
    assert lista.para_lista() == [1, 2]


def test_remover_em(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (1, 2, 3, 4):
        lista.inserir_fim(valor)
    assert lista.remover_em(2) == 2
    assert lista.para_lista() == [1, 3, 4]


def test_remover_unico_elemento(lista: ListaSimplesmenteEncadeada) -> None:
    lista.inserir_fim(42)
    assert lista.remover_fim() == 42
    assert lista.esta_vazia()


def test_remover_de_lista_vazia_levanta_erro(
    lista: ListaSimplesmenteEncadeada,
) -> None:
    with pytest.raises(ListaVaziaError):
        lista.remover_inicio()
    with pytest.raises(ListaVaziaError):
        lista.remover_fim()
    with pytest.raises(ListaVaziaError):
        lista.remover_em(1)


def test_remover_em_posicao_invalida(lista: ListaSimplesmenteEncadeada) -> None:
    lista.inserir_fim(1)
    with pytest.raises(PosicaoInvalidaError):
        lista.remover_em(2)


def test_buscar(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (10, 20, 30):
        lista.inserir_fim(valor)
    assert lista.buscar(10) == 1
    assert lista.buscar(20) == 2
    assert lista.buscar(99) is None


def test_limpar(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (1, 2, 3):
        lista.inserir_fim(valor)
    assert lista.limpar() == 3
    assert lista.esta_vazia()
    assert lista.limpar() == 0


def test_iteracao(lista: ListaSimplesmenteEncadeada) -> None:
    for valor in (5, 6, 7):
        lista.inserir_fim(valor)
    assert list(lista) == [5, 6, 7]
    assert len(lista) == 3
