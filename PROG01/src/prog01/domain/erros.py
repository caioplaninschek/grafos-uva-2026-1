"""Exceções da camada de domínio.

As regras de negócio sinalizam situações inválidas levantando estas exceções.
A camada de apresentação as captura e traduz em mensagens para o usuário — o
domínio nunca realiza entrada/saída.
"""
from __future__ import annotations


class ErroDeDominio(Exception):
    """Erro base de qualquer violação das regras de domínio."""


class ListaVaziaError(ErroDeDominio):
    """Levantado ao tentar uma operação que exige ao menos um elemento."""

    def __init__(self) -> None:
        super().__init__("A lista está vazia.")


class PosicaoInvalidaError(ErroDeDominio):
    """Levantado quando uma posição informada está fora do intervalo válido."""

    def __init__(self, posicao: int, minimo: int, maximo: int) -> None:
        self.posicao = posicao
        self.minimo = minimo
        self.maximo = maximo
        super().__init__(
            f"Posição {posicao} inválida — "
            f"informe um valor entre {minimo} e {maximo}."
        )
