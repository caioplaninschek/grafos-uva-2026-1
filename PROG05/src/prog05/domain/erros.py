from __future__ import annotations


class ErroDeDominio(Exception):
    pass


class ArvoreVaziaError(ErroDeDominio):
    def __init__(self) -> None:
        super().__init__("A árvore está vazia.")


class ValorDuplicadoError(ErroDeDominio):
    def __init__(self, valor: int) -> None:
        super().__init__(f"Valor {valor} já existe na árvore.")


class ValorNaoEncontradoError(ErroDeDominio):
    def __init__(self, valor: int) -> None:
        super().__init__(f"Valor {valor} não encontrado na árvore.")
