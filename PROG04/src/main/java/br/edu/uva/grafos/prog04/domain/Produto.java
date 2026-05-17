package br.edu.uva.grafos.prog04.domain;

public final class Produto {

    private final int    codigo;
    private final double preco;
    private final int    quantidade;

    public Produto(int codigo, double preco, int quantidade) {
        this.codigo     = codigo;
        this.preco      = preco;
        this.quantidade = quantidade;
    }

    public int    getCodigo()     { return codigo; }
    public double getPreco()      { return preco; }
    public int    getQuantidade() { return quantidade; }

    /** Valor total em estoque com desconto aplicado (preço × quantidade × (1 - taxa/100)). */
    public double precoFinalEstoque(double taxaDesconto) {
        return preco * quantidade * (1.0 - taxaDesconto / 100.0);
    }
}
