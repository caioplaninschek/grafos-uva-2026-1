"""Lista linear simplesmente encadeada — estrutura de dados de domínio."""
from __future__ import annotations

from collections.abc import Iterator

from prog01.domain.erros import ListaVaziaError, PosicaoInvalidaError
from prog01.domain.no import No


class ListaSimplesmenteEncadeada:
    """Lista linear simplesmente encadeada de valores inteiros.

    Convenção de posições: esta API é **1-based** — a primeira posição é 1.
    A estrutura não realiza entrada/saída; situações inválidas são sinalizadas
    por exceções de domínio (`ListaVaziaError`, `PosicaoInvalidaError`).
    """

    def __init__(self) -> None:
        self._cabeca: No | None = None
        self._tamanho: int = 0

    # ------------------------------------------------------------------ #
    # Consultas de estado
    # ------------------------------------------------------------------ #

    @property
    def tamanho(self) -> int:
        """Quantidade de elementos na lista."""
        return self._tamanho

    def esta_vazia(self) -> bool:
        """Indica se a lista não possui elementos."""
        return self._cabeca is None

    def __len__(self) -> int:
        return self._tamanho

    def __iter__(self) -> Iterator[int]:
        atual = self._cabeca
        while atual is not None:
            yield atual.valor
            atual = atual.proximo

    # ------------------------------------------------------------------ #
    # Inserções
    # ------------------------------------------------------------------ #

    def inserir_inicio(self, valor: int) -> None:
        """Insere um valor como novo primeiro elemento da lista."""
        self._cabeca = No(valor, self._cabeca)
        self._tamanho += 1

    def inserir_fim(self, valor: int) -> None:
        """Insere um valor como novo último elemento da lista."""
        if self._cabeca is None:
            self.inserir_inicio(valor)
            return
        ultimo = self._cabeca
        while ultimo.proximo is not None:
            ultimo = ultimo.proximo
        ultimo.proximo = No(valor)
        self._tamanho += 1

    def inserir_em(self, valor: int, posicao: int) -> None:
        """Insere um valor em uma posição específica (1 a tamanho + 1)."""
        if posicao < 1 or posicao > self._tamanho + 1:
            raise PosicaoInvalidaError(posicao, 1, self._tamanho + 1)
        if posicao == 1:
            self.inserir_inicio(valor)
            return
        anterior = self._no_em(posicao - 1)
        anterior.proximo = No(valor, anterior.proximo)
        self._tamanho += 1

    # ------------------------------------------------------------------ #
    # Remoções
    # ------------------------------------------------------------------ #

    def remover_inicio(self) -> int:
        """Remove e retorna o valor do primeiro elemento."""
        if self._cabeca is None:
            raise ListaVaziaError()
        removido = self._cabeca
        self._cabeca = removido.proximo
        self._tamanho -= 1
        return removido.valor

    def remover_fim(self) -> int:
        """Remove e retorna o valor do último elemento."""
        if self._cabeca is None:
            raise ListaVaziaError()
        if self._cabeca.proximo is None:
            return self.remover_inicio()
        anterior = self._cabeca
        while anterior.proximo is not None and anterior.proximo.proximo is not None:
            anterior = anterior.proximo
        valor = anterior.proximo.valor  # type: ignore[union-attr]
        anterior.proximo = None
        self._tamanho -= 1
        return valor

    def remover_em(self, posicao: int) -> int:
        """Remove e retorna o valor da posição específica (1 a tamanho)."""
        if self._cabeca is None:
            raise ListaVaziaError()
        if posicao < 1 or posicao > self._tamanho:
            raise PosicaoInvalidaError(posicao, 1, self._tamanho)
        if posicao == 1:
            return self.remover_inicio()
        anterior = self._no_em(posicao - 1)
        removido = anterior.proximo
        assert removido is not None
        anterior.proximo = removido.proximo
        self._tamanho -= 1
        return removido.valor

    # ------------------------------------------------------------------ #
    # Consulta e leitura
    # ------------------------------------------------------------------ #

    def buscar(self, valor: int) -> int | None:
        """Retorna a posição 1-based da primeira ocorrência, ou ``None``."""
        for posicao, atual in enumerate(self, start=1):
            if atual == valor:
                return posicao
        return None

    def para_lista(self) -> list[int]:
        """Retorna uma cópia dos valores em uma lista do Python."""
        return list(self)

    def limpar(self) -> int:
        """Esvazia a lista e retorna quantos elementos foram liberados."""
        liberados = self._tamanho
        self._cabeca = None
        self._tamanho = 0
        return liberados

    # ------------------------------------------------------------------ #
    # Interno
    # ------------------------------------------------------------------ #

    def _no_em(self, posicao: int) -> No:
        """Retorna o nó na posição informada. Uso interno; assume posição válida."""
        atual = self._cabeca
        for _ in range(posicao - 1):
            assert atual is not None
            atual = atual.proximo
        assert atual is not None
        return atual
