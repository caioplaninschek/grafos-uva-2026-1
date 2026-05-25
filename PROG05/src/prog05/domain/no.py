from __future__ import annotations


class No:
    __slots__ = ("valor", "esquerda", "direita")

    def __init__(
        self,
        valor: int,
        esquerda: "No | None" = None,
        direita: "No | None" = None,
    ) -> None:
        self.valor    = valor
        self.esquerda = esquerda
        self.direita  = direita
