from __future__ import annotations

from prog05.domain.erros import (
    ArvoreVaziaError,
    ValorDuplicadoError,
    ValorNaoEncontradoError,
)
from prog05.domain.no import No

# Representação imutável da árvore para a camada de apresentação:
# (valor, subárvore_esquerda, subárvore_direita); None para subárvore vazia.
EstruturaArvore = tuple[int, "EstruturaArvore | None", "EstruturaArvore | None"]


class ArvoreBinariaDeBusca:
    """Árvore Binária de Busca (BST) com chaves inteiras únicas.

    Invariantes:
        - Para todo nó v: chaves da subárvore esquerda < v.valor < chaves da direita.
        - Não admite duplicatas (rejeita com ValorDuplicadoError).
    """

    def __init__(self) -> None:
        self._raiz: No | None = None
        self._tamanho: int    = 0

    # ── Propriedades ─────────────────────────────────────────────────────────

    @property
    def tamanho(self) -> int:
        return self._tamanho

    def esta_vazia(self) -> bool:
        return self._raiz is None

    def altura(self) -> int:
        """Maior profundidade da árvore. Convenção: árvore vazia tem altura -1."""
        return self._altura(self._raiz)

    # ── Inserção ─────────────────────────────────────────────────────────────
 
    def inserir(self, valor: int) -> list[int]:
        caminho: list[int] = []
        self._raiz = self._inserir(self._raiz, valor, caminho)
        self._tamanho += 1
        return caminho
 
    def _inserir(self, no: No | None, valor: int, caminho: list[int]) -> No:
        if no is None:
            return No(valor)
        caminho.append(no.valor)
        if valor < no.valor:
            no.esquerda = self._inserir(no.esquerda, valor, caminho)
        elif valor > no.valor:
            no.direita  = self._inserir(no.direita, valor, caminho)
        else:
            raise ValorDuplicadoError(valor)
        return no
 
    # ── Busca ────────────────────────────────────────────────────────────────
 
    def buscar(self, valor: int) -> tuple[bool, list[int]]:
        caminho: list[int] = []
        encontrado = self._buscar(self._raiz, valor, caminho) is not None
        return encontrado, caminho
 
    def _buscar(self, no: No | None, valor: int, caminho: list[int]) -> No | None:
        if no is None:
            return None
        caminho.append(no.valor)
        if no.valor == valor:
            return no
        if valor < no.valor:
            return self._buscar(no.esquerda, valor, caminho)
        return self._buscar(no.direita, valor, caminho)
 
    # ── Remoção ──────────────────────────────────────────────────────────────
 
    def remover(self, valor: int) -> list[int]:
        if self._raiz is None:
            raise ArvoreVaziaError()
        caminho: list[int] = []
        self._raiz = self._remover(self._raiz, valor, caminho)
        self._tamanho -= 1
        return caminho
 
    def _remover(self, no: No | None, valor: int, caminho: list[int]) -> No | None:
        if no is None:
            raise ValorNaoEncontradoError(valor)
        caminho.append(no.valor)
        if valor < no.valor:
            no.esquerda = self._remover(no.esquerda, valor, caminho)
            return no
        if valor > no.valor:
            no.direita = self._remover(no.direita, valor, caminho)
            return no
        # Caso 1: folha
        if no.esquerda is None and no.direita is None:
            return None
        # Caso 2: um único filho
        if no.esquerda is None:
            return no.direita
        if no.direita is None:
            return no.esquerda
        # Caso 3: dois filhos — substitui pelo sucessor in-order
        sucessor       = self._minimo(no.direita)
        no.valor       = sucessor.valor
        no.direita     = self._remover_minimo(no.direita)
        return no
 
    def _minimo(self, no: No) -> No:
        while no.esquerda is not None:
            no = no.esquerda
        return no
 
    def _remover_minimo(self, no: No) -> No | None:
        if no.esquerda is None:
            return no.direita
        no.esquerda = self._remover_minimo(no.esquerda)
        return no

    # ── Percursos / projeções ────────────────────────────────────────────────

    def em_ordem(self) -> list[int]:
        """Retorna as chaves em ordem crescente."""
        resultado: list[int] = []
        self._em_ordem(self._raiz, resultado)
        return resultado

    def _em_ordem(self, no: No | None, acc: list[int]) -> None:
        if no is None:
            return
        self._em_ordem(no.esquerda, acc)
        acc.append(no.valor)
        self._em_ordem(no.direita, acc)

    def estrutura(self) -> EstruturaArvore | None:
        """Snapshot imutável da árvore (tuplas) para a UI renderizar sem tocar nos nós."""
        return self._estrutura(self._raiz)

    def _estrutura(self, no: No | None) -> EstruturaArvore | None:
        if no is None:
            return None
        return (no.valor, self._estrutura(no.esquerda), self._estrutura(no.direita))

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _altura(self, no: No | None) -> int:
        if no is None:
            return -1
        return 1 + max(self._altura(no.esquerda), self._altura(no.direita))
