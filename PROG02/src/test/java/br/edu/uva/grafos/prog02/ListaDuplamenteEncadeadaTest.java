package br.edu.uva.grafos.prog02;

import br.edu.uva.grafos.prog02.domain.ListaDuplamenteEncadeada;
import br.edu.uva.grafos.prog02.domain.ListaVaziaError;
import br.edu.uva.grafos.prog02.domain.Produto;
import br.edu.uva.grafos.prog02.domain.ProdutoNaoEncontradoError;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ListaDuplamenteEncadeadaTest {

    private ListaDuplamenteEncadeada lista;

    @BeforeEach
    void setUp() {
        lista = new ListaDuplamenteEncadeada();
    }

    // ── Estado inicial ────────────────────────────────────────────────────────

    @Test
    void deveIniciarVazia() {
        assertTrue(lista.estaVazia());
        assertEquals(0, lista.getTamanho());
        assertTrue(lista.paraLista().isEmpty());
    }

    // ── Inserção ─────────────────────────────────────────────────────────────

    @Test
    void deveInserirPrimeiroElemento() {
        lista.inserir(produto(1, "Alpha"));
        assertFalse(lista.estaVazia());
        assertEquals(1, lista.getTamanho());
    }

    @Test
    void deveInserirEmOrdemNoFim() {
        lista.inserir(produto(1, "Alpha"));
        lista.inserir(produto(2, "Beta"));
        lista.inserir(produto(3, "Gamma"));
        List<Produto> resultado = lista.paraLista();
        assertEquals(List.of(1, 2, 3),
                resultado.stream().map(Produto::getCodigo).toList());
    }

    @Test
    void deveAceitarCodigosRepetidos() {
        lista.inserir(produto(1, "Alpha"));
        lista.inserir(produto(1, "Beta"));
        assertEquals(2, lista.getTamanho());
    }

    // ── Exclusão ─────────────────────────────────────────────────────────────

    @Test
    void deveExcluirUnicoElemento() {
        lista.inserir(produto(10, "Solo"));
        Produto removido = lista.excluir(10);
        assertEquals(10, removido.getCodigo());
        assertTrue(lista.estaVazia());
    }

    @Test
    void deveExcluirDoInicio() {
        lista.inserir(produto(1, "A"));
        lista.inserir(produto(2, "B"));
        lista.inserir(produto(3, "C"));
        lista.excluir(1);
        List<Integer> codigos = lista.paraLista().stream().map(Produto::getCodigo).toList();
        assertEquals(List.of(2, 3), codigos);
    }

    @Test
    void deveExcluirDoFim() {
        lista.inserir(produto(1, "A"));
        lista.inserir(produto(2, "B"));
        lista.inserir(produto(3, "C"));
        lista.excluir(3);
        List<Integer> codigos = lista.paraLista().stream().map(Produto::getCodigo).toList();
        assertEquals(List.of(1, 2), codigos);
    }

    @Test
    void deveExcluirDoMeio() {
        lista.inserir(produto(1, "A"));
        lista.inserir(produto(2, "B"));
        lista.inserir(produto(3, "C"));
        lista.excluir(2);
        List<Integer> codigos = lista.paraLista().stream().map(Produto::getCodigo).toList();
        assertEquals(List.of(1, 3), codigos);
    }

    @Test
    void deveRetornarProdutoExcluido() {
        lista.inserir(produto(42, "Quarenta e Dois"));
        Produto p = lista.excluir(42);
        assertEquals("Quarenta e Dois", p.getNome());
    }

    // ── Erros de domínio ─────────────────────────────────────────────────────

    @Test
    void excluirEmListaVaziaLancaListaVaziaError() {
        assertThrows(ListaVaziaError.class, () -> lista.excluir(1));
    }

    @Test
    void excluirCodigoInexistenteLancaProdutoNaoEncontradoError() {
        lista.inserir(produto(1, "A"));
        assertThrows(ProdutoNaoEncontradoError.class, () -> lista.excluir(99));
    }

    // ── Encadeamento duplo ────────────────────────────────────────────────────

    @Test
    void deveManterEncadeamentoBidirecional() {
        lista.inserir(produto(1, "A"));
        lista.inserir(produto(2, "B"));
        lista.inserir(produto(3, "C"));
        lista.excluir(2);
        // Inserir novo e verificar que a lista continua íntegra
        lista.inserir(produto(4, "D"));
        List<Integer> codigos = lista.paraLista().stream().map(Produto::getCodigo).toList();
        assertEquals(List.of(1, 3, 4), codigos);
    }

    @Test
    void devePermitirEsvaziarERepovoar() {
        lista.inserir(produto(1, "A"));
        lista.inserir(produto(2, "B"));
        lista.excluir(1);
        lista.excluir(2);
        assertTrue(lista.estaVazia());
        lista.inserir(produto(3, "C"));
        assertEquals(1, lista.getTamanho());
    }

    // ── Helper ───────────────────────────────────────────────────────────────

    private Produto produto(int codigo, String nome) {
        return new Produto(codigo, nome);
    }
}
