package br.edu.uva.grafos.prog02.domain;

public final class Produto {

    private final int codigo;
    private final String nome;

    public Produto(int codigo, String nome) {
        this.codigo = codigo;
        this.nome   = nome;
    }

    public int    getCodigo() { return codigo; }
    public String getNome()   { return nome; }
}
