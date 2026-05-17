from __future__ import annotations


class ErroDeDominio(Exception):
    pass


class ListaVaziaError(ErroDeDominio):
    def __init__(self) -> None:
        super().__init__("A lista está vazia.")


class PosicaoInvalidaError(ErroDeDominio):
    def __init__(self, posicao: int, minimo: int, maximo: int) -> None:
        super().__init__(
            f"Posição {posicao} inválida. Informe um valor entre {minimo} e {maximo}."
        )


class ValorNaoEncontradoError(ErroDeDominio):
    def __init__(self, valor: int) -> None:
        super().__init__(f"Valor {valor} não encontrado na lista.")
