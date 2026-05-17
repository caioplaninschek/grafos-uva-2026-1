package br.edu.uva.grafos.prog04.domain;

import java.util.ArrayList;
import java.util.List;

/**
 * Lista circular duplamente encadeada com sentinela.
 *
 * A sentinela simplifica as operações de borda: `sentinela.proximo` é o
 * primeiro nó real e `sentinela.anterior` é o último. A lista vazia tem
 * ambos os campos da sentinela apontando para ela mesma.
 */
public final class ListaCircularDuplamenteEncadeada {

    private final No  sentinela;
    private int       tamanho;

    public ListaCircularDuplamenteEncadeada() {
        sentinela          = new No(null);
        sentinela.proximo  = sentinela;
        sentinela.anterior = sentinela;
    }

    // ── Inserção ─────────────────────────────────────────────────────────────

    public void inserir(Produto produto) {
        No novo           = new No(produto);
        No ultimo         = sentinela.anterior;
        // Insere entre o último nó real e a sentinela.
        novo.anterior     = ultimo;
        novo.proximo      = sentinela;
        ultimo.proximo    = novo;
        sentinela.anterior = novo;
        tamanho++;
    }

    // ── Consulta ─────────────────────────────────────────────────────────────

    public List<Produto> paraLista() {
        List<Produto> resultado = new ArrayList<>(tamanho);
        for (No n = sentinela.proximo; n != sentinela; n = n.proximo) {
            resultado.add(n.dado);
        }
        return resultado;
    }

    public int     getTamanho() { return tamanho; }
    public boolean estaVazia()  { return sentinela.proximo == sentinela; }

    // ── Relatório ─────────────────────────────────────────────────────────────

    /**
     * Aplica a taxa de desconto à lista e retorna o relatório calculado.
     *
     * @param taxaDesconto percentual entre 0 e 100 (ex: 10.0 para 10%).
     */
    public Relatorio processarRelatorio(double taxaDesconto) {
        if (taxaDesconto < 0 || taxaDesconto > 100) throw new TaxaInvalidaError(taxaDesconto);
        if (estaVazia())                             throw new ListaVaziaError();

        List<LinhaRelatorio> linhas = new ArrayList<>(tamanho);
        int acimaDe5000 = 0;

        for (No n = sentinela.proximo; n != sentinela; n = n.proximo) {
            double valorFinal = n.dado.precoFinalEstoque(taxaDesconto);
            linhas.add(new LinhaRelatorio(n.dado.getCodigo(), valorFinal));
            if (n.dado.getQuantidade() > 5000) acimaDe5000++;
        }
        return new Relatorio(taxaDesconto, linhas, acimaDe5000);
    }

    // ── DTOs de relatório ─────────────────────────────────────────────────────

    public record LinhaRelatorio(int codigo, double precoFinalEstoque) {}

    public record Relatorio(
            double             taxaDesconto,
            List<LinhaRelatorio> linhas,
            int                produtosAcimaDe5000) {}
}
