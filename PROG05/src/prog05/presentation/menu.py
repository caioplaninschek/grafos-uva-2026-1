"""Menu do PROG05 — define as opções específicas deste programa."""
from __future__ import annotations

from prog05.application.arvore_service import ArvoreService
from prog05.presentation.componentes import ConsoleUI, ItemMenu


def construir_itens(ui: ConsoleUI, service: ArvoreService) -> list[ItemMenu]:
    """Monta as opções do menu, ligando cada uma à sua ação."""

    def inserir() -> None:
        valor = ui.ler_inteiro("Valor a inserir")
        caminho = service.inserir(valor)
        ui.sucesso(f"Valor {valor} inserido na árvore.")
        ui.caminho_algoritmo("Caminho percorrido", caminho)

    def imprimir_em_ordem() -> None:
        if service.esta_vazia():
            ui.aviso("A árvore está vazia — não há o que imprimir.")
            return
        ui.info(f"Em-ordem ({service.tamanho} elemento(s)):")
        ui.lista_em_ordem(service.em_ordem())

    def mostrar_arvore() -> None:
        if service.esta_vazia():
            ui.aviso("A árvore está vazia — não há o que desenhar.")
            return
        ui.info(
            f"{service.tamanho} elemento(s) · altura {service.altura()} "
            f"(Esq = esquerda, Dir = direita):"
        )
        ui.arvore_hierarquica(service.estrutura())

    def buscar() -> None:
        if service.esta_vazia():
            ui.aviso("A árvore está vazia — não há o que pesquisar.")
            return
        valor = ui.ler_inteiro("Valor a buscar")
        encontrado, caminho = service.buscar(valor)
        if encontrado:
            ui.sucesso(f"Valor {valor} encontrado na árvore.")
            ui.caminho_algoritmo("Caminho de busca", caminho)
        else:
            ui.aviso(f"Valor {valor} não encontrado na árvore.")
            ui.caminho_algoritmo("Caminho de busca (antes de falhar)", caminho)

    def excluir() -> None:
        if service.esta_vazia():
            ui.aviso("A árvore está vazia — não há o que excluir.")
            return
        valor = ui.ler_inteiro("Valor a excluir")
        caminho = service.remover(valor)
        ui.sucesso(f"Valor {valor} removido da árvore.")
        ui.caminho_algoritmo("Caminho percorrido até o nó", caminho)

    def sair() -> None:
        ui.despedida()

    return [
        ItemMenu("1", "Inserir",                inserir),
        ItemMenu("2", "Imprimir (em-ordem)",    imprimir_em_ordem),
        ItemMenu("3", "Mostrar árvore",         mostrar_arvore),
        ItemMenu("4", "Buscar",                 buscar),
        ItemMenu("5", "Excluir",                excluir),
        ItemMenu("0", "Sair",                   sair, encerra=True),
    ]
