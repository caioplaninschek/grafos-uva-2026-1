package br.edu.uva.grafos.prog04;

import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada;
import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada.Relatorio;
import br.edu.uva.grafos.prog04.domain.ListaVaziaError;
import br.edu.uva.grafos.prog04.domain.Produto;
import br.edu.uva.grafos.prog04.domain.TaxaInvalidaError;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ListaCircularDuplamenteEncadeadaTest {

    private ListaCircularDuplamenteEncadeada lista;

    @BeforeEach
    void setUp() {
        lista = new ListaCircularDuplamenteEncadeada();
    }

    // ── Estado inicial ────────────────────────────────────────────────────────

    @Test
    void deveIniciarVazia() {
        assertTrue(lista.estaVazia());
        assertEquals(0, lista.getTamanho());
        assertTrue(lista.paraLista().isEmpty());
    }

    // ── Inserção e listagem ───────────────────────────────────────────────────

    @Test
    void deveInserirEmOrdem() {
        lista.inserir(produto(1, 10.0, 100));
        lista.inserir(produto(2, 20.0, 200));
        lista.inserir(produto(3, 30.0, 300));
        List<Integer> codigos = lista.paraLista().stream().map(Produto::getCodigo).toList();
        assertEquals(List.of(1, 2, 3), codigos);
    }

    @Test
    void deveManterEncadeamentoBidirecional() {
        lista.inserir(produto(1, 5.0, 10));
        lista.inserir(produto(2, 10.0, 20));
        lista.inserir(produto(3, 15.0, 30));
        assertEquals(3, lista.getTamanho());
        assertFalse(lista.estaVazia());
    }

    // ── Relatório ─────────────────────────────────────────────────────────────

    @Test
    void deveProduzirRelatorioComTaxaZero() {
        lista.inserir(produto(1, 100.0, 50));
        Relatorio r = lista.processarRelatorio(0.0);
        assertEquals(1, r.linhas().size());
        assertEquals(5000.0, r.linhas().get(0).precoFinalEstoque(), 0.001);
    }

    @Test
    void deveProduzirRelatorioComDesconto10Porcento() {
        lista.inserir(produto(1, 100.0, 50));
        Relatorio r = lista.processarRelatorio(10.0);
        assertEquals(4500.0, r.linhas().get(0).precoFinalEstoque(), 0.001);
    }

    @Test
    void deveContarProdutosAcimaDe5000() {
        lista.inserir(produto(1, 1.0, 5001));   // acima
        lista.inserir(produto(2, 1.0, 5000));   // exatamente 5000 — não conta
        lista.inserir(produto(3, 1.0, 4999));   // abaixo
        lista.inserir(produto(4, 1.0, 10000));  // acima
        Relatorio r = lista.processarRelatorio(0.0);
        assertEquals(2, r.produtosAcimaDe5000());
    }

    @Test
    void deveGerarRelatorioParaTresItensDeTesteSemDesconto() {
        lista.inserir(produto(101, 50.0, 100));
        lista.inserir(produto(202, 75.0, 200));
        lista.inserir(produto(303, 30.0, 500));
        Relatorio r = lista.processarRelatorio(0.0);
        assertEquals(3, r.linhas().size());
        assertEquals(5000.0,  r.linhas().get(0).precoFinalEstoque(), 0.001);
        assertEquals(15000.0, r.linhas().get(1).precoFinalEstoque(), 0.001);
        assertEquals(15000.0, r.linhas().get(2).precoFinalEstoque(), 0.001);
    }

    @Test
    void deveGerarRelatorioComDesconto20Porcento() {
        lista.inserir(produto(1, 100.0, 10));
        Relatorio r = lista.processarRelatorio(20.0);
        assertEquals(800.0, r.linhas().get(0).precoFinalEstoque(), 0.001);
    }

    // ── Erros ─────────────────────────────────────────────────────────────────

    @Test
    void relatorioEmListaVaziaLancaListaVaziaError() {
        assertThrows(ListaVaziaError.class, () -> lista.processarRelatorio(10.0));
    }

    @Test
    void taxaNegativaLancaTaxaInvalidaError() {
        lista.inserir(produto(1, 10.0, 1));
        assertThrows(TaxaInvalidaError.class, () -> lista.processarRelatorio(-1.0));
    }

    @Test
    void taxaAcimaDe100LancaTaxaInvalidaError() {
        lista.inserir(produto(1, 10.0, 1));
        assertThrows(TaxaInvalidaError.class, () -> lista.processarRelatorio(101.0));
    }

    @Test
    void taxaExatamente100EhValida() {
        lista.inserir(produto(1, 100.0, 10));
        Relatorio r = lista.processarRelatorio(100.0);
        assertEquals(0.0, r.linhas().get(0).precoFinalEstoque(), 0.001);
    }

    // ── Helper ────────────────────────────────────────────────────────────────

    private Produto produto(int codigo, double preco, int quantidade) {
        return new Produto(codigo, preco, quantidade);
    }
}
