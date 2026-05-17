package br.edu.uva.grafos.prog02.domain;

final class No {
    Produto dado;
    No      anterior;
    No      proximo;

    No(Produto dado) {
        this.dado = dado;
    }
}
