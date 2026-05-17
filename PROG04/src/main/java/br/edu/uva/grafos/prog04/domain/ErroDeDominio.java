package br.edu.uva.grafos.prog04.domain;

public class ErroDeDominio extends RuntimeException {
    public ErroDeDominio(String mensagem) {
        super(mensagem);
    }
}
