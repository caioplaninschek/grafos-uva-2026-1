package br.edu.uva.grafos.prog02.presentation;

final class Tema {

    static final String RESET   = "\033[0m";
    static final String BOLD    = "\033[1m";

    // Paleta idêntica ao PROG01 (Python/rich)
    static final String ACCENT  = "\033[38;2;124;58;237m";   // #7c3aed roxo
    static final String CYAN    = "\033[38;2;34;211;238m";   // #22d3ee ciano
    static final String SUCCESS = "\033[38;2;52;211;153m";   // #34d399 verde
    static final String ERROR   = "\033[38;2;251;113;133m";  // #fb7185 vermelho
    static final String WARNING = "\033[38;2;251;191;36m";   // #fbbf24 âmbar
    static final String MUTED   = "\033[38;2;113;113;122m";  // #71717a cinza
    static final String WHITE   = "\033[38;2;248;250;252m";  // #f8fafc branco

    static final String NOME_APP  = "PROG02 · Lista Duplamente Encadeada";
    static final String SUBTITULO = "Grafos Aplicados à Computação — UVA";

    private Tema() {}
}
