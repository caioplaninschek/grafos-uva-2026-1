package br.edu.uva.grafos.prog02.application;

import br.edu.uva.grafos.prog02.domain.ListaDuplamenteEncadeada;
import br.edu.uva.grafos.prog02.domain.Produto;

import java.util.List;

public final class ListaService {

    private final ListaDuplamenteEncadeada lista = new ListaDuplamenteEncadeada();

    public void    inserir(Produto produto)   { lista.inserir(produto); }
    public Produto excluir(int codigo)        { return lista.excluir(codigo); }
    public List<Produto> elementos()          { return lista.paraLista(); }
    public int     tamanho()                  { return lista.getTamanho(); }
    public boolean estaVazia()                { return lista.estaVazia(); }
}
