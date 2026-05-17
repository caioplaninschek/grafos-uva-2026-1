package br.edu.uva.grafos.prog02.presentation;

record ItemMenu(String tecla, String rotulo, Runnable acao, boolean encerra) {

    ItemMenu(String tecla, String rotulo, Runnable acao) {
        this(tecla, rotulo, acao, false);
    }
}
