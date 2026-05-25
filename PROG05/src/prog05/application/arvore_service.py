from __future__ import annotations

from prog05.domain.arvore_binaria_de_busca import (
    ArvoreBinariaDeBusca,
    EstruturaArvore,
)


class ArvoreService:
    """Casos de uso do PROG05 — orquestra a Árvore Binária de Busca."""

    def __init__(self) -> None:
        self._arvore = ArvoreBinariaDeBusca()

    def inserir(self, valor: int) -> list[int]:
        return self._arvore.inserir(valor)

    def buscar(self, valor: int) -> tuple[bool, list[int]]:
        return self._arvore.buscar(valor)

    def remover(self, valor: int) -> list[int]:
        return self._arvore.remover(valor)

    def em_ordem(self) -> list[int]:
        return self._arvore.em_ordem()

    def estrutura(self) -> EstruturaArvore | None:
        return self._arvore.estrutura()

    @property
    def tamanho(self) -> int:
        return self._arvore.tamanho

    def altura(self) -> int:
        return self._arvore.altura()

    def esta_vazia(self) -> bool:
        return self._arvore.esta_vazia()
