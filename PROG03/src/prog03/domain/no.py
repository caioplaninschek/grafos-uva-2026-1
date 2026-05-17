from __future__ import annotations


class No:
    __slots__ = ("valor", "proximo")

    def __init__(self, valor: int, proximo: "No | None" = None) -> None:
        self.valor   = valor
        self.proximo = proximo
