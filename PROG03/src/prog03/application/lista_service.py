from __future__ import annotations

from prog03.domain.lista_circular_simplesmente_encadeada import (
    ListaCircularSimplesmenteEncadeada,
)


class ListaService:
    """Casos de uso do PROG03 — orquestra a lista circular."""

    def __init__(self) -> None:
        self._lista = ListaCircularSimplesmenteEncadeada()

    def inserir(self, valor: int) -> None:
        self._lista.inserir(valor)

    def remover_inicio(self) -> int:
        return self._lista.remover_inicio()

    def remover_fim(self) -> int:
        return self._lista.remover_fim()

    def remover_valor(self, valor: int) -> int:
        return self._lista.remover_valor(valor)

    def alterar_em(self, posicao: int, novo_valor: int) -> int:
        return self._lista.alterar_em(posicao, novo_valor)

    def buscar(self, valor: int) -> int | None:
        return self._lista.buscar(valor)

    def elementos(self) -> list[int]:
        return self._lista.para_lista()

    @property
    def tamanho(self) -> int:
        return self._lista.tamanho

    def esta_vazia(self) -> bool:
        return self._lista.esta_vazia()
