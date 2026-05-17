package br.edu.uva.grafos.prog02.presentation;

import br.edu.uva.grafos.prog02.application.ListaService;
import br.edu.uva.grafos.prog02.domain.Produto;

import java.util.List;

/**
 * Define as opções do menu do PROG02.
 * A base reutilizável (ConsoleUI, ItemMenu) vive em seus próprios arquivos;
 * aqui só se declaram as ações específicas deste programa.
 */
final class Menu {

    private Menu() {}

    static List<ItemMenu> construirItens(ConsoleUI ui, ListaService service) {

        Runnable inserir = () -> {
            int    codigo = ui.lerInteiro("Código do produto");
            String nome   = ui.lerString("Nome do produto");
            service.inserir(new Produto(codigo, nome));
            ui.sucesso("Produto " + codigo + " inserido na lista.");
        };

        Runnable excluir = () -> {
            if (service.estaVazia()) {
                ui.aviso("A lista está vazia — não há o que excluir.");
                return;
            }
            int    codigo = ui.lerInteiro("Código do produto a excluir");
            Produto p     = service.excluir(codigo);
            ui.sucesso("Produto '" + p.getNome() + "' (código " + p.getCodigo() + ") excluído.");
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
            new ItemMenu("1", "Inserir produto", inserir),
            new ItemMenu("2", "Excluir produto", excluir),
            new ItemMenu("3", "Exibir lista",    exibir),
            new ItemMenu("0", "Sair",            sair,   true)
        );
    }
}
