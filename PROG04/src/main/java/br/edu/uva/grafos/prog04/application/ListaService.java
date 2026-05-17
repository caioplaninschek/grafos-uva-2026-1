package br.edu.uva.grafos.prog04.application;

import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada;
import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada.Relatorio;
import br.edu.uva.grafos.prog04.domain.Produto;

import java.util.List;

public final class ListaService {

    private final ListaCircularDuplamenteEncadeada lista = new ListaCircularDuplamenteEncadeada();
    private double taxaDesconto = 0.0;

    public void inserir(Produto produto)          { lista.inserir(produto); }
    public void definirTaxa(double taxa)          { taxaDesconto = taxa; }
    public double getTaxaDesconto()               { return taxaDesconto; }
    public List<Produto> elementos()              { return lista.paraLista(); }
    public int tamanho()                          { return lista.getTamanho(); }
    public boolean estaVazia()                    { return lista.estaVazia(); }
    public Relatorio processarRelatorio()         { return lista.processarRelatorio(taxaDesconto); }
}
