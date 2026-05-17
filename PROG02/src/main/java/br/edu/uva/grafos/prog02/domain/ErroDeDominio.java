package br.edu.uva.grafos.prog02.domain;

public class ErroDeDominio extends RuntimeException {
    public ErroDeDominio(String mensagem) {
        super(mensagem);
    }
}
