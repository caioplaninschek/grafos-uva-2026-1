package br.edu.uva.grafos.prog04.presentation;

import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada.LinhaRelatorio;
import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada.Relatorio;
import br.edu.uva.grafos.prog04.domain.Produto;

import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Scanner;
import java.util.Set;

import static br.edu.uva.grafos.prog04.presentation.Tema.*;

/**
 * Renderizador ANSI reutilizável — base idêntica para PROG02 e PROG04.
 */
final class ConsoleUI {

    private static final int INTERNO    = 60;

    // Colunas da tabela de produtos (4 colunas)
    private static final int COL_POS    = 2;
    private static final int COL_CODIGO = 7;
    private static final int COL_PRECO  = 10;
    private static final int COL_QTD    = 30;
    // Total: 1+(2+2)+1+(2+7)+1+(2+10)+1+(2+30)+1 = 62 ✓

    // Colunas da tabela de relatório (2 colunas)
    private static final int REL_CODIGO = 7;
    private static final int REL_VALOR  = 48;
    // Total: 1+(2+7)+1+(2+48)+1 = 62 ✓

    private final Scanner in;

    ConsoleUI() {
        this.in = new Scanner(new InputStreamReader(System.in, StandardCharsets.UTF_8));
    }

    // ── Navegação ────────────────────────────────────────────────────────────

    void limpar() {
        System.out.print("\033[2J\033[H");
        System.out.flush();
    }

    void cabecalho() {
        ln(ACCENT + "┏" + "━".repeat(INTERNO) + "┓" + RESET);
        ln(bordaConteudo(centrar(NOME_APP,  ACCENT + BOLD, INTERNO), ACCENT));
        ln(bordaConteudo(centrar(SUBTITULO, MUTED,         INTERNO), ACCENT));
        ln(ACCENT + "┗" + "━".repeat(INTERNO) + "┛" + RESET);
        System.out.println();
    }

    void menu(String titulo, List<ItemMenu> itens) {
        ln(bordaTituloMenu(titulo));
        for (ItemMenu item : itens) ln(linhaMenu(item));
        ln(CYAN + "╰" + "─".repeat(INTERNO) + "╯" + RESET);
    }

    void rodapeStatus(String msg) {
        System.out.println();
        ln("  " + MUTED + "─ " + msg + RESET);
    }

    void tituloAcao(String rotulo) {
        System.out.println();
        ln("  " + ACCENT + "▸ " + WHITE + BOLD + rotulo + RESET);
        System.out.println();
    }

    // ── Mensagens ────────────────────────────────────────────────────────────

    void sucesso(String msg) { ln("  " + SUCCESS + "✓ " + WHITE + msg + RESET); }
    void erro(String msg)    { ln("  " + ERROR   + "✗ " + WHITE + msg + RESET); }
    void aviso(String msg)   { ln("  " + WARNING + "! " + WHITE + msg + RESET); }
    void info(String msg)    { ln("  " + CYAN    + "· " + WHITE + msg + RESET); }

    // ── Tabela de produtos ───────────────────────────────────────────────────

    void tabelaProdutos(List<Produto> produtos) {
        System.out.println();
        ln(CYAN + "╭" + "─".repeat(COL_POS+2) + "┬" + "─".repeat(COL_CODIGO+2)
                + "┬" + "─".repeat(COL_PRECO+2) + "┬" + "─".repeat(COL_QTD+2) + "╮" + RESET);
        linhaProd(String.format("%-"+COL_POS+"s","#"),
                  String.format("%-"+COL_CODIGO+"s","Código"),
                  String.format("%-"+COL_PRECO+"s","Preço"),
                  String.format("%-"+COL_QTD+"s","Quantidade"), true);
        ln(CYAN + "├" + "─".repeat(COL_POS+2) + "┼" + "─".repeat(COL_CODIGO+2)
                + "┼" + "─".repeat(COL_PRECO+2) + "┼" + "─".repeat(COL_QTD+2) + "┤" + RESET);
        int pos = 1;
        for (Produto p : produtos) {
            linhaProd(String.format("%"+COL_POS+"d", pos++),
                      String.format("%"+COL_CODIGO+"d", p.getCodigo()),
                      String.format("%"+COL_PRECO+".2f", p.getPreco()),
                      String.format("%-"+COL_QTD+"d", p.getQuantidade()), false);
        }
        ln(CYAN + "╰" + "─".repeat(COL_POS+2) + "┴" + "─".repeat(COL_CODIGO+2)
                + "┴" + "─".repeat(COL_PRECO+2) + "┴" + "─".repeat(COL_QTD+2) + "╯" + RESET);
        System.out.println();
    }

    // ── Tabela de relatório ──────────────────────────────────────────────────

    void tabelaRelatorio(Relatorio relatorio) {
        System.out.println();
        ln("  " + MUTED + "Taxa de desconto aplicada: " + WHITE + BOLD
                + String.format("%.2f%%", relatorio.taxaDesconto()) + RESET);
        System.out.println();

        ln(CYAN + "╭" + "─".repeat(REL_CODIGO+2) + "┬" + "─".repeat(REL_VALOR+2) + "╮" + RESET);
        linhaRel(String.format("%-"+REL_CODIGO+"s","Código"),
                 String.format("%-"+REL_VALOR+"s","Preço Final em Estoque"), true);
        ln(CYAN + "├" + "─".repeat(REL_CODIGO+2) + "┼" + "─".repeat(REL_VALOR+2) + "┤" + RESET);
        for (LinhaRelatorio l : relatorio.linhas()) {
            linhaRel(String.format("%"+REL_CODIGO+"d", l.codigo()),
                     String.format("R$ %,.2f", l.precoFinalEstoque()), false);
        }
        ln(CYAN + "╰" + "─".repeat(REL_CODIGO+2) + "┴" + "─".repeat(REL_VALOR+2) + "╯" + RESET);
        System.out.println();
        ln("  " + MUTED + "Produtos com quantidade > 5000: " + WHITE + BOLD
                + relatorio.produtosAcimaDe5000() + RESET);
        System.out.println();
    }

    // ── Entrada ──────────────────────────────────────────────────────────────

    String lerOpcao(Set<String> teclas) {
        System.out.println();
        while (true) {
            System.out.print("  " + ACCENT + "→ " + WHITE + "Escolha: " + RESET);
            System.out.flush();
            String linha = in.nextLine().trim();
            if (teclas.contains(linha)) return linha;
            ln("  " + ERROR + "✗ " + WHITE + "Opção inválida. Tente: "
                    + String.join(", ", teclas.stream().sorted().toList()) + RESET);
        }
    }

    int lerInteiro(String rotulo) {
        while (true) {
            System.out.print("  " + ACCENT + "→ " + WHITE + rotulo + ": " + RESET);
            System.out.flush();
            try { return Integer.parseInt(in.nextLine().trim()); }
            catch (NumberFormatException e) {
                ln("  " + ERROR + "✗ " + WHITE + "Informe um número inteiro válido." + RESET);
            }
        }
    }

    double lerDouble(String rotulo) {
        while (true) {
            System.out.print("  " + ACCENT + "→ " + WHITE + rotulo + ": " + RESET);
            System.out.flush();
            try { return Double.parseDouble(in.nextLine().trim().replace(",", ".")); }
            catch (NumberFormatException e) {
                ln("  " + ERROR + "✗ " + WHITE + "Informe um número válido (ex: 9.99 ou 9,99)." + RESET);
            }
        }
    }

    void pausar() {
        System.out.println();
        System.out.print("  " + MUTED + "Pressione ENTER para continuar..." + RESET);
        System.out.flush();
        in.nextLine();
    }

    void despedida() {
        limpar();
        cabecalho();
        System.out.println();
        ln(CYAN + "╭" + "─".repeat(INTERNO) + "╮" + RESET);
        ln(bordaFina(centrar("Obrigado por usar o PROG04!", ACCENT + BOLD, INTERNO), CYAN));
        ln(bordaFina(centrar("Até logo!",                   MUTED,         INTERNO), CYAN));
        ln(CYAN + "╰" + "─".repeat(INTERNO) + "╯" + RESET);
        System.out.println();
        System.out.print("  " + MUTED + "Pressione ENTER para fechar..." + RESET);
        System.out.flush();
        try { in.nextLine(); } catch (java.util.NoSuchElementException ignored) {}
    }

    // ── Helpers privados ─────────────────────────────────────────────────────

    private String centrar(String visivel, String cor, int largura) {
        int pad = Math.max(0, largura - visivel.length());
        int esq = pad / 2;
        return " ".repeat(esq) + cor + visivel + RESET + " ".repeat(pad - esq);
    }

    private String bordaConteudo(String c60, String cor) {
        return cor + "┃" + RESET + c60 + cor + "┃" + RESET;
    }

    private String bordaFina(String c60, String cor) {
        return cor + "│" + RESET + c60 + cor + "│" + RESET;
    }

    private String bordaTituloMenu(String titulo) {
        String t = " " + titulo + " ";
        int d = Math.max(0, INTERNO - t.length());
        int e = d / 2;
        return CYAN + "╭" + "─".repeat(e) + BOLD + t + RESET + CYAN + "─".repeat(d-e) + "╮" + RESET;
    }

    private String linhaMenu(ItemMenu item) {
        String corTecla = item.encerra() ? ERROR + BOLD : CYAN + BOLD;
        String conteudo = "  " + corTecla + item.tecla() + RESET + "   " + WHITE + item.rotulo() + RESET;
        int pad         = Math.max(0, INTERNO - (6 + item.rotulo().length()));
        return CYAN + "│" + RESET + conteudo + " ".repeat(pad) + CYAN + "│" + RESET;
    }

    private void linhaProd(String c1, String c2, String c3, String c4, boolean negrito) {
        String cor = negrito ? BOLD : WHITE;
        System.out.print(CYAN + "│ " + RESET + cor + c1 + RESET + CYAN + " │ " + RESET);
        System.out.print(cor + c2 + RESET + CYAN + " │ " + RESET);
        System.out.print(cor + c3 + RESET + CYAN + " │ " + RESET);
        System.out.println(cor + String.format("%-"+COL_QTD+"s", c4) + RESET + CYAN + " │" + RESET);
    }

    private void linhaRel(String c1, String c2, boolean negrito) {
        String cor = negrito ? BOLD : WHITE;
        System.out.print(CYAN + "│ " + RESET + cor + c1 + RESET + CYAN + " │ " + RESET);
        System.out.println(cor + String.format("%-"+REL_VALOR+"s", c2) + RESET + CYAN + " │" + RESET);
    }

    private void ln(String s) { System.out.println(s); }
}
