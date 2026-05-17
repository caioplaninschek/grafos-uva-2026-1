package br.edu.uva.grafos.prog02.presentation;

import br.edu.uva.grafos.prog02.domain.Produto;

import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Scanner;
import java.util.Set;

import static br.edu.uva.grafos.prog02.presentation.Tema.*;

/**
 * Renderizador ANSI reutilizável — base idêntica para PROG02 e PROG04.
 * Toda lógica de layout está aqui; os programas só fornecem seus próprios itens de menu.
 */
final class ConsoleUI {

    // Dimensões da caixa: 1 borda + 60 interno + 1 borda = 62 colunas visíveis.
    private static final int INTERNO = 60;

    // Larguras das colunas da tabela de produtos.
    private static final int COL_POS    = 2;  // "#" alinhado à direita
    private static final int COL_CODIGO = 7;  // código alinhado à direita
    private static final int COL_NOME   = 43; // nome truncado, alinhado à esquerda
    // Separadores (│) + espaços: 1+1+COL_POS+1+1+1+COL_CODIGO+1+1+1+COL_NOME+1+1 = 62 ✓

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
        println(ACCENT + "┏" + "━".repeat(INTERNO) + "┓" + RESET);
        println(bordaConteudo(centrarComCor(NOME_APP,  ACCENT + BOLD, INTERNO), ACCENT));
        println(bordaConteudo(centrarComCor(SUBTITULO, MUTED,         INTERNO), ACCENT));
        println(ACCENT + "┗" + "━".repeat(INTERNO) + "┛" + RESET);
        System.out.println();
    }

    void menu(String titulo, List<ItemMenu> itens) {
        println(bordaTituloMenu(titulo));
        for (ItemMenu item : itens) {
            println(linhaMenu(item));
        }
        println(CYAN + "╰" + "─".repeat(INTERNO) + "╯" + RESET);
    }

    void rodapeStatus(String msg) {
        System.out.println();
        println("  " + MUTED + "─ " + msg + RESET);
    }

    void tituloAcao(String rotulo) {
        System.out.println();
        println("  " + ACCENT + "▸ " + WHITE + BOLD + rotulo + RESET);
        System.out.println();
    }

    // ── Mensagens ────────────────────────────────────────────────────────────

    void sucesso(String msg) { println("  " + SUCCESS + "✓ " + WHITE + msg + RESET); }
    void erro(String msg)    { println("  " + ERROR   + "✗ " + WHITE + msg + RESET); }
    void aviso(String msg)   { println("  " + WARNING + "! " + WHITE + msg + RESET); }
    void info(String msg)    { println("  " + CYAN    + "· " + WHITE + msg + RESET); }

    // ── Tabela de produtos ───────────────────────────────────────────────────

    void tabelaProdutos(List<Produto> produtos) {
        System.out.println();
        // Borda superior
        ln(CYAN + "╭" + "─".repeat(COL_POS + 2) + "┬" + "─".repeat(COL_CODIGO + 2)
                + "┬" + "─".repeat(COL_NOME + 2) + "╮" + RESET);
        // Cabeçalho
        linhaTabelaTexto(String.format("%-" + COL_POS + "s", "#"),
                         String.format("%-" + COL_CODIGO + "s", "Código"),
                         String.format("%-" + COL_NOME + "s", "Nome"), true);
        // Separador
        ln(CYAN + "├" + "─".repeat(COL_POS + 2) + "┼" + "─".repeat(COL_CODIGO + 2)
                + "┼" + "─".repeat(COL_NOME + 2) + "┤" + RESET);
        // Linhas de dados
        int pos = 1;
        for (Produto p : produtos) {
            linhaTabelaTexto(
                    String.format("%" + COL_POS + "d", pos++),
                    String.format("%" + COL_CODIGO + "d", p.getCodigo()),
                    truncar(p.getNome(), COL_NOME), false);
        }
        // Borda inferior
        ln(CYAN + "╰" + "─".repeat(COL_POS + 2) + "┴" + "─".repeat(COL_CODIGO + 2)
                + "┴" + "─".repeat(COL_NOME + 2) + "╯" + RESET);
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
            println("  " + ERROR + "✗ " + WHITE + "Opção inválida. Tente: "
                    + String.join(", ", teclas.stream().sorted().toList()) + RESET);
        }
    }

    int lerInteiro(String rotulo) {
        while (true) {
            System.out.print("  " + ACCENT + "→ " + WHITE + rotulo + ": " + RESET);
            System.out.flush();
            String linha = in.nextLine().trim();
            try {
                return Integer.parseInt(linha);
            } catch (NumberFormatException e) {
                println("  " + ERROR + "✗ " + WHITE + "Informe um número inteiro válido." + RESET);
            }
        }
    }

    String lerString(String rotulo) {
        while (true) {
            System.out.print("  " + ACCENT + "→ " + WHITE + rotulo + ": " + RESET);
            System.out.flush();
            String linha = in.nextLine().trim();
            if (!linha.isEmpty()) return linha;
            println("  " + ERROR + "✗ " + WHITE + "O campo não pode estar vazio." + RESET);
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
        println(CYAN + "╭" + "─".repeat(INTERNO) + "╮" + RESET);
        println(bordaFina(centrarComCor("Obrigado por usar o PROG02!", ACCENT + BOLD, INTERNO), CYAN));
        println(bordaFina(centrarComCor("Até logo!",                    MUTED,         INTERNO), CYAN));
        println(CYAN + "╰" + "─".repeat(INTERNO) + "╯" + RESET);
        System.out.println();
        System.out.print("  " + MUTED + "Pressione ENTER para fechar..." + RESET);
        System.out.flush();
        try { in.nextLine(); } catch (java.util.NoSuchElementException ignored) {}
    }

    // ── Helpers privados ─────────────────────────────────────────────────────

    /** Centra `visivel` em um campo de `largura` colunas, aplicando `cor` ao texto. */
    private String centrarComCor(String visivel, String cor, int largura) {
        int pad  = Math.max(0, largura - visivel.length());
        int esq  = pad / 2;
        int dir  = pad - esq;
        return " ".repeat(esq) + cor + visivel + RESET + " ".repeat(dir);
    }

    /** Linha de conteúdo dentro de uma caixa pesada (┃): cabeçalho. */
    private String bordaConteudo(String conteudo60, String corBorda) {
        return corBorda + "┃" + RESET + conteudo60 + corBorda + "┃" + RESET;
    }

    /** Linha de conteúdo dentro de uma caixa fina (│): painéis arredondados. */
    private String bordaFina(String conteudo60, String corBorda) {
        return corBorda + "│" + RESET + conteudo60 + corBorda + "│" + RESET;
    }

    /** Borda superior do menu com título embutido nas riscas. */
    private String bordaTituloMenu(String titulo) {
        String t  = " " + titulo + " ";
        int dashes = Math.max(0, INTERNO - t.length());
        int esq    = dashes / 2;
        int dir    = dashes - esq;
        return CYAN + "╭" + "─".repeat(esq) + BOLD + t + RESET + CYAN + "─".repeat(dir) + "╮" + RESET;
    }

    /** Linha de item de menu dentro da caixa. */
    private String linhaMenu(ItemMenu item) {
        String corTecla = item.encerra() ? ERROR + BOLD : CYAN + BOLD;
        String conteudo = "  " + corTecla + item.tecla() + RESET + "   " + WHITE + item.rotulo() + RESET;
        int visivelLen  = 2 + 1 + 3 + item.rotulo().length();
        int pad         = Math.max(0, INTERNO - visivelLen);
        return CYAN + "│" + RESET + conteudo + " ".repeat(pad) + CYAN + "│" + RESET;
    }

    /** Imprime uma linha de dados ou cabeçalho da tabela. */
    private void linhaTabelaTexto(String col1, String col2, String col3, boolean negrito) {
        String cor = negrito ? BOLD : WHITE;
        System.out.print(CYAN + "│ " + RESET);
        System.out.print(cor + col1 + RESET);
        System.out.print(CYAN + " │ " + RESET);
        System.out.print(cor + col2 + RESET);
        System.out.print(CYAN + " │ " + RESET);
        System.out.print(cor + String.format("%-" + COL_NOME + "s", col3) + RESET);
        System.out.println(CYAN + " │" + RESET);
    }

    private String truncar(String s, int max) {
        if (s.length() <= max) return s;
        return s.substring(0, max - 1) + "…";
    }

    private void println(String s) { System.out.println(s); }
    private void ln(String s)      { System.out.println(s); }
}
