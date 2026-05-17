package br.edu.uva.grafos.prog02.domain;

public final class ProdutoNaoEncontradoError extends ErroDeDominio {
    public ProdutoNaoEncontradoError(int codigo) {
        super("Produto com código " + codigo + " não encontrado na lista.");
    }
}
