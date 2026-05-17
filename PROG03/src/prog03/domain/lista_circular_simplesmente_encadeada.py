from __future__ import annotations

from prog03.domain.erros import (
    ListaVaziaError,
    PosicaoInvalidaError,
    ValorNaoEncontradoError,
)
from prog03.domain.no import No


class ListaCircularSimplesmenteEncadeada:
    """Lista circular com apenas o ponteiro de início.

    Invariante: se a lista não está vazia, o campo `proximo` do último nó
    aponta para `_inicio`, fechando o anel.
    """

    def __init__(self) -> None:
        self._inicio: No | None = None
        self._tamanho: int = 0

    # ── Propriedades ─────────────────────────────────────────────────────────

    @property
    def tamanho(self) -> int:
        return self._tamanho

    def esta_vazia(self) -> bool:
        return self._inicio is None

    # ── Inserção ─────────────────────────────────────────────────────────────

    def inserir(self, valor: int) -> None:
        """Insere ao final da lista (padrão para listas circulares)."""
        novo = No(valor)
        if self._inicio is None:
            novo.proximo = novo          # aponta para si mesmo
            self._inicio = novo
        else:
            ultimo = self._ultimo()
            novo.proximo    = self._inicio
            ultimo.proximo  = novo
        self._tamanho += 1

    # ── Remoção ──────────────────────────────────────────────────────────────

    def remover_inicio(self) -> int:
        if self._inicio is None:
            raise ListaVaziaError()
        valor = self._inicio.valor
        if self._tamanho == 1:
            self._inicio = None
        else:
            ultimo = self._ultimo()
            self._inicio   = self._inicio.proximo
            ultimo.proximo = self._inicio
        self._tamanho -= 1
        return valor

    def remover_fim(self) -> int:
        if self._inicio is None:
            raise ListaVaziaError()
        if self._tamanho == 1:
            return self.remover_inicio()
        # Percorre até o penúltimo nó (cujo proximo.proximo aponta para inicio).
        penultimo = self._inicio
        while penultimo.proximo.proximo is not self._inicio:
            penultimo = penultimo.proximo
        # penultimo.proximo é o último nó.
        valor             = penultimo.proximo.valor
        penultimo.proximo = self._inicio
        self._tamanho    -= 1
        return valor

    def remover_valor(self, valor: int) -> int:
        if self._inicio is None:
            raise ListaVaziaError()
        if self._inicio.valor == valor:
            return self.remover_inicio()
        anterior = self._inicio
        atual    = self._inicio.proximo
        for _ in range(self._tamanho - 1):
            if atual.valor == valor:
                anterior.proximo = atual.proximo
                self._tamanho -= 1
                return atual.valor
            anterior = atual
            atual    = atual.proximo
        raise ValorNaoEncontradoError(valor)

    # ── Alteração e consulta ──────────────────────────────────────────────────

    def alterar_em(self, posicao: int, novo_valor: int) -> int:
        """Altera o valor na posição (base-1) e retorna o valor antigo."""
        no = self._no_em(posicao)
        antigo      = no.valor
        no.valor    = novo_valor
        return antigo

    def buscar(self, valor: int) -> int | None:
        """Retorna a posição (base-1) do valor, ou None se não encontrado."""
        if self._inicio is None:
            return None
        atual = self._inicio
        for pos in range(1, self._tamanho + 1):
            if atual.valor == valor:
                return pos
            atual = atual.proximo
        return None

    # ── Listagem ─────────────────────────────────────────────────────────────

    def para_lista(self) -> list[int]:
        if self._inicio is None:
            return []
        resultado: list[int] = []
        atual = self._inicio
        for _ in range(self._tamanho):
            resultado.append(atual.valor)
            atual = atual.proximo
        return resultado

    def limpar(self) -> int:
        n = self._tamanho
        self._inicio  = None
        self._tamanho = 0
        return n

    # ── Helpers privados ─────────────────────────────────────────────────────

    def _ultimo(self) -> No:
        """Retorna o último nó (cujo proximo é _inicio)."""
        no = self._inicio
        while no.proximo is not self._inicio:  # type: ignore[union-attr]
            no = no.proximo                     # type: ignore[assignment]
        return no  # type: ignore[return-value]

    def _no_em(self, posicao: int) -> No:
        if posicao < 1 or posicao > self._tamanho:
            raise PosicaoInvalidaError(posicao, 1, self._tamanho)
        no = self._inicio
        for _ in range(posicao - 1):
            no = no.proximo  # type: ignore[assignment]
        return no  # type: ignore[return-value]
