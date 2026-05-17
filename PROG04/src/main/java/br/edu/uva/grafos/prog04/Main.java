/**
 * PROG04 — Lista Circular Duplamente Encadeada.
 *
 * Disciplina : Grafos Aplicados à Computação — UVA (2026.1)
 * Aluno      : Caio Parada Oliveira Planinschek
 * RA         : 1240205596
 *
 * Ponto de entrada e raiz de composição. Instancia e conecta as camadas e
 * protege a execução: nenhuma falha fecha a janela de console sem explicação.
 */
package br.edu.uva.grafos.prog04;

import br.edu.uva.grafos.prog04.presentation.Controlador;

public final class Main {

    public static void main(String[] args) {
        try {
            new Controlador().executar();
            System.exit(0);
        } catch (Exception e) {
            System.err.println("\n[ERRO INESPERADO] O programa encontrou uma falha:\n");
            e.printStackTrace(System.err);
            System.err.println("\nPressione ENTER para sair...");
            System.err.flush();
            try { System.in.read(); } catch (Exception ignored) {}
            System.exit(1);
        }
    }
}
