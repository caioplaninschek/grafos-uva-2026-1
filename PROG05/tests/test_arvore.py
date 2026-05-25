from __future__ import annotations

import pytest

from prog05.domain.arvore_binaria_de_busca import ArvoreBinariaDeBusca
from prog05.domain.erros import (
    ArvoreVaziaError,
    ValorDuplicadoError,
    ValorNaoEncontradoError,
)


def test_arvore_inicialmente_vazia() -> None:
    arvore = ArvoreBinariaDeBusca()
    assert arvore.tamanho == 0
    assert arvore.altura() == -1
    assert arvore.esta_vazia() is True
    assert arvore.em_ordem() == []
    assert arvore.estrutura() is None


def test_insercao_e_propriedades() -> None:
    arvore = ArvoreBinariaDeBusca()
    
    # Inserindo raiz — caminho deve ser vazio
    assert arvore.inserir(40) == []
    assert arvore.tamanho == 1
    assert arvore.altura() == 0
    assert arvore.esta_vazia() is False
    assert arvore.em_ordem() == [40]
    assert arvore.estrutura() == (40, None, None)

    # Inserindo subárvore esquerda e direita — caminho passa pela raiz
    assert arvore.inserir(20) == [40]
    assert arvore.inserir(60) == [40]
    assert arvore.tamanho == 3
    assert arvore.altura() == 1
    assert arvore.em_ordem() == [20, 40, 60]
    assert arvore.estrutura() == (40, (20, None, None), (60, None, None))


def test_rejeita_duplicatas() -> None:
    arvore = ArvoreBinariaDeBusca()
    arvore.inserir(40)
    arvore.inserir(20)
    
    with pytest.raises(ValorDuplicadoError) as exc_info:
        arvore.inserir(40)
    assert "Valor 40 já existe" in str(exc_info.value)

    with pytest.raises(ValorDuplicadoError):
        arvore.inserir(20)


def test_busca() -> None:
    arvore = ArvoreBinariaDeBusca()
    valores = [40, 20, 60, 10, 30, 50, 70]
    for v in valores:
        arvore.inserir(v)

    # Buscar existentes — valida caminhos exatos
    assert arvore.buscar(40) == (True, [40])
    assert arvore.buscar(20) == (True, [40, 20])
    assert arvore.buscar(60) == (True, [40, 60])
    assert arvore.buscar(10) == (True, [40, 20, 10])
    assert arvore.buscar(30) == (True, [40, 20, 30])
    assert arvore.buscar(50) == (True, [40, 60, 50])
    assert arvore.buscar(70) == (True, [40, 60, 70])

    # Buscar inexistentes — caminhos mostram a travessia até falhar
    assert arvore.buscar(5) == (False, [40, 20, 10])
    assert arvore.buscar(25) == (False, [40, 20, 30])
    assert arvore.buscar(45) == (False, [40, 60, 50])
    assert arvore.buscar(80) == (False, [40, 60, 70])


def test_remocao_folha() -> None:
    arvore = ArvoreBinariaDeBusca()
    arvore.inserir(40)
    arvore.inserir(20)
    arvore.inserir(10)
    
    # Remove 10 (folha)
    assert arvore.remover(10) == [40, 20, 10]
    assert arvore.tamanho == 2
    assert arvore.em_ordem() == [20, 40]
    assert arvore.buscar(10) == (False, [40, 20])
    assert arvore.estrutura() == (40, (20, None, None), None)


def test_remocao_um_filho() -> None:
    arvore = ArvoreBinariaDeBusca()
    arvore.inserir(40)
    arvore.inserir(20)
    arvore.inserir(10)
    
    # Remove 20 (tem filho 10)
    assert arvore.remover(20) == [40, 20]
    assert arvore.tamanho == 2
    assert arvore.em_ordem() == [10, 40]
    assert arvore.buscar(20) == (False, [40, 10])
    assert arvore.estrutura() == (40, (10, None, None), None)


def test_remocao_dois_filhos() -> None:
    arvore = ArvoreBinariaDeBusca()
    valores = [40, 20, 60, 10, 30, 50, 70]
    for v in valores:
        arvore.inserir(v)

    # Remover raiz (40) — caminho retornado é o caminho até localizar a raiz ([40])
    assert arvore.remover(40) == [40]
    assert arvore.tamanho == 6
    assert arvore.em_ordem() == [10, 20, 30, 50, 60, 70]
    assert arvore.buscar(40) == (False, [50, 20, 30]) # Busca falha na nova raiz 50, indo para 20 e depois para 30
    
    assert arvore.estrutura() == (
        50,
        (20, (10, None, None), (30, None, None)),
        (60, None, (70, None, None))
    )


def test_erros_de_remocao() -> None:
    arvore = ArvoreBinariaDeBusca()
    
    # Remover de árvore vazia
    with pytest.raises(ArvoreVaziaError):
        arvore.remover(40)

    # Remover valor inexistente
    arvore.inserir(40)
    with pytest.raises(ValorNaoEncontradoError) as exc_info:
        arvore.remover(20)
    assert "Valor 20 não encontrado" in str(exc_info.value)
