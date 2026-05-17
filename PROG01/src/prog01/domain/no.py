"""Nó de uma lista simplesmente encadeada."""
from __future__ import annotations


class No:
    """Elemento individual da lista.

    Guarda um valor e a referência para o próximo nó. Em uma lista
    *simplesmente* encadeada há um único sentido de ligação: para frente.
    """

    __slots__ = ("valor", "proximo")

    def __init__(self, valor: int, proximo: "No | None" = None) -> None:
        self.valor: int = valor
        self.proximo: No | None = proximo

    def __repr__(self) -> str:
        return f"No(valor={self.valor!r})"
