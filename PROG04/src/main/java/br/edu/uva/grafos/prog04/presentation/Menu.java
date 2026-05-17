package br.edu.uva.grafos.prog04.presentation;

import br.edu.uva.grafos.prog04.application.ListaService;
import br.edu.uva.grafos.prog04.domain.ListaCircularDuplamenteEncadeada.Relatorio;
import br.edu.uva.grafos.prog04.domain.Produto;

import java.util.List;

final class Menu {

    private Menu() {}

    static List<ItemMenu> construirItens(ConsoleUI ui, ListaService service) {

        Runnable cadastrar = () -> {
            int    codigo     = ui.lerInteiro("Código do produto");
            double preco      = ui.lerDouble("Preço unitário (ex: 9.99)");
            int    quantidade = ui.lerInteiro("Quantidade em estoque");
            service.inserir(new Produto(codigo, preco, quantidade));
            ui.sucesso("Produto " + codigo + " cadastrado na lista.");
        };

        Runnable definirTaxa = () -> {
            double taxa = ui.lerDouble("Taxa de desconto % (ex: 10.0)");
            if (taxa < 0 || taxa > 100) {
                ui.erro(String.format("Taxa %.2f%% inválida. Informe entre 0 e 100.", taxa));
                return;
            }
            service.definirTaxa(taxa);
            ui.sucesso(String.format("Taxa de desconto definida: %.2f%%", taxa));
        };

        Runnable relatorio = () -> {
            if (service.estaVazia()) {
                ui.aviso("A lista está vazia — cadastre produtos primeiro.");
                return;
            }
            ui.info(String.format("Processando relatório com taxa de %.2f%%...", service.getTaxaDesconto()));
            Relatorio r = service.processarRelatorio();
            ui.tabelaRelatorio(r);
        };

        Runnable exibir = () -> {
            List<Produto> elementos = service.elementos();
            if (elementos.isEmpty()) {
                ui.aviso("A lista está vazia.");
                return;
            }
            ui.info("A lista possui " + elementos.size() + " produto(s):");
            ui.tabelaProdutos(elementos);
        };

        Runnable sair = ui::despedida;

        return List.of(
            new ItemMenu("1", "Cadastrar produto",             cadastrar),
            new ItemMenu("2", "Definir taxa de desconto",      definirTaxa),
            new ItemMenu("3", "Processar e exibir relatório",  relatorio),
            new ItemMenu("4", "Exibir lista",                  exibir),
            new ItemMenu("0", "Sair",                          sair,       true)
        );
    }
}
