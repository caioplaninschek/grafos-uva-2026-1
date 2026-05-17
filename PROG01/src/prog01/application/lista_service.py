"""Casos de uso da Lista Simplesmente Encadeada — camada de aplicação."""
from __future__ import annotations

from prog01.domain.lista_simplesmente_encadeada import ListaSimplesmenteEncadeada


class ListaService:
    """Orquestra as operações do menu sobre a lista de domínio.

    É a fronteira que a camada de apresentação consome: a apresentação aciona
    casos de uso por aqui e nunca manipula a estrutura de domínio diretamente.
    """

    def __init__(self) -> None:
        self._lista = ListaSimplesmenteEncadeada()

    @property
    def tamanho(self) -> int:
        """Quantidade de elementos atualmente na lista."""
        return self._lista.tamanho

    def esta_vazia(self) -> bool:
        """Indica se a lista não possui elementos."""
        return self._lista.esta_vazia()

    def inserir_inicio(self, valor: int) -> None:
        """Caso de uso: inserir um valor no início da lista."""
        self._lista.inserir_inicio(valor)

    def inserir_fim(self, valor: int) -> None:
        """Caso de uso: inserir um valor no fim da lista."""
        self._lista.inserir_fim(valor)

    def inserir_em(self, valor: int, posicao: int) -> None:
        """Caso de uso: inserir um valor em uma posição específica (1-based)."""
        self._lista.inserir_em(valor, posicao)

    def remover_inicio(self) -> int:
        """Caso de uso: remover o primeiro elemento; retorna o valor removido."""
        return self._lista.remover_inicio()

    def remover_fim(self) -> int:
        """Caso de uso: remover o último elemento; retorna o valor removido."""
        return self._lista.remover_fim()

    def remover_em(self, posicao: int) -> int:
        """Caso de uso: remover o elemento de uma posição; retorna o valor."""
        return self._lista.remover_em(posicao)

    def consultar(self, valor: int) -> int | None:
        """Caso de uso: localizar um valor; retorna a posição 1-based ou None."""
        return self._lista.buscar(valor)

    def elementos(self) -> list[int]:
        """Caso de uso: obter todos os valores da lista, em ordem."""
        return self._lista.para_lista()

    def liberar(self) -> int:
        """Caso de uso: esvaziar a lista; retorna quantos elementos saíram."""
        return self._lista.limpar()
