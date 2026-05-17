package br.edu.uva.grafos.prog02.domain;

import java.util.ArrayList;
import java.util.List;

public final class ListaDuplamenteEncadeada {

    private No  inicio;
    private No  fim;
    private int tamanho;

    public void inserir(Produto produto) {
        No novo = new No(produto);
        if (inicio == null) {
            inicio = fim = novo;
        } else {
            novo.anterior  = fim;
            fim.proximo    = novo;
            fim            = novo;
        }
        tamanho++;
    }

    public Produto excluir(int codigo) {
        if (inicio == null) throw new ListaVaziaError();
        No atual = inicio;
        while (atual != null) {
            if (atual.dado.getCodigo() == codigo) {
                desligar(atual);
                tamanho--;
                return atual.dado;
            }
            atual = atual.proximo;
        }
        throw new ProdutoNaoEncontradoError(codigo);
    }

    public List<Produto> paraLista() {
        List<Produto> resultado = new ArrayList<>(tamanho);
        for (No n = inicio; n != null; n = n.proximo) {
            resultado.add(n.dado);
        }
        return resultado;
    }

    public int     getTamanho() { return tamanho; }
    public boolean estaVazia()  { return inicio == null; }

    private void desligar(No no) {
        if (no.anterior != null) no.anterior.proximo = no.proximo;
        else                     inicio              = no.proximo;

        if (no.proximo != null) no.proximo.anterior = no.anterior;
        else                    fim                 = no.anterior;
    }
}
