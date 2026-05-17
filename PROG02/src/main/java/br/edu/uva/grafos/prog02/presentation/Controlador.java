package br.edu.uva.grafos.prog02.presentation;

import br.edu.uva.grafos.prog02.application.ListaService;
import br.edu.uva.grafos.prog02.domain.ErroDeDominio;

import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

/**
 * Liga a interface de console aos casos de uso da aplicação.
 * Espelha o Controlador do PROG01 (Python), adaptado para Java.
 */
public final class Controlador {

    private final ConsoleUI        ui;
    private final ListaService     service;
    private final List<ItemMenu>   itens;
    private final Set<String>      teclas;

    public Controlador() {
        Terminal.preparar();
        this.ui      = new ConsoleUI();
        this.service = new ListaService();
        this.itens   = Menu.construirItens(ui, service);
        this.teclas  = itens.stream().map(ItemMenu::tecla).collect(Collectors.toSet());
    }

    public void executar() {
        while (true) {
            desenharMenu();
            String    tecla = ui.lerOpcao(teclas);
            ItemMenu  item  = itens.stream()
                                   .filter(i -> i.tecla().equals(tecla))
                                   .findFirst()
                                   .orElseThrow();

            ui.limpar();
            ui.cabecalho();
            ui.tituloAcao(item.rotulo());

            try {
                item.acao().run();
            } catch (ErroDeDominio e) {
                ui.erro(e.getMessage());
            }

            if (item.encerra()) return;
            ui.pausar();
        }
    }

    private void desenharMenu() {
        ui.limpar();
        ui.cabecalho();
        ui.menu("MENU PRINCIPAL", itens);
        ui.rodapeStatus("Lista atual: " + service.tamanho() + " elemento(s).");
    }
}
