package br.edu.uva.grafos.prog04.presentation;

final class Tema {

    static final String RESET   = "\033[0m";
    static final String BOLD    = "\033[1m";

    static final String ACCENT  = "\033[38;2;124;58;237m";
    static final String CYAN    = "\033[38;2;34;211;238m";
    static final String SUCCESS = "\033[38;2;52;211;153m";
    static final String ERROR   = "\033[38;2;251;113;133m";
    static final String WARNING = "\033[38;2;251;191;36m";
    static final String MUTED   = "\033[38;2;113;113;122m";
    static final String WHITE   = "\033[38;2;248;250;252m";

    static final String NOME_APP  = "PROG04 · Lista Circular Duplamente Encadeada";
    static final String SUBTITULO = "Grafos Aplicados à Computação — UVA";

    private Tema() {}
}
