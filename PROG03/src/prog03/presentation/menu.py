"""Menu do PROG03 — define as opções específicas deste programa."""
from __future__ import annotations

from prog03.application.lista_service import ListaService
from prog03.presentation.componentes import ConsoleUI, ItemMenu


def construir_itens(ui: ConsoleUI, service: ListaService) -> list[ItemMenu]:
    """Monta as opções do menu, ligando cada uma à sua ação."""

    def adicionar() -> None:
        valor = ui.ler_inteiro("Valor a adicionar")
        service.inserir(valor)
        ui.sucesso(f"Valor {valor} adicionado ao final da lista.")

    def excluir_primeiro() -> None:
        valor = service.remover_inicio()
        ui.sucesso(f"Primeiro elemento ({valor}) removido da lista.")

    def mostrar_lista() -> None:
        elementos = service.elementos()
        if not elementos:
            ui.aviso("A lista está vazia.")
            return
        ui.info(f"A lista possui {len(elementos)} elemento(s):")
        ui.tabela_elementos(elementos)

    def alterar_valor() -> None:
        if service.esta_vazia():
            ui.aviso("A lista está vazia — não há o que alterar.")
            return
        posicao    = ui.ler_inteiro(f"Posição a alterar (1 a {service.tamanho})")
        novo_valor = ui.ler_inteiro("Novo valor")
        antigo     = service.alterar_em(posicao, novo_valor)
        ui.sucesso(f"Posição {posicao}: {antigo} → {novo_valor}.")

    def pesquisar_valor() -> None:
        if service.esta_vazia():
            ui.aviso("A lista está vazia — não há o que pesquisar.")
            return
        valor   = ui.ler_inteiro("Valor a pesquisar")
        posicao = service.buscar(valor)
        if posicao is None:
            ui.aviso(f"Valor {valor} não encontrado na lista.")
        else:
            ui.sucesso(f"Valor {valor} encontrado na posição {posicao}.")

    def excluir_especifico() -> None:
        if service.esta_vazia():
            ui.aviso("A lista está vazia — não há o que excluir.")
            return
        valor = ui.ler_inteiro("Valor a excluir")
        service.remover_valor(valor)
        ui.sucesso(f"Valor {valor} removido da lista.")

    def excluir_ultimo() -> None:
        valor = service.remover_fim()
        ui.sucesso(f"Último elemento ({valor}) removido da lista.")

    def sair() -> None:
        ui.despedida()

    return [
        ItemMenu("1", "Adicionar",         adicionar),
        ItemMenu("2", "Excluir o primeiro", excluir_primeiro),
        ItemMenu("3", "Mostra lista",       mostrar_lista),
        ItemMenu("4", "Alterar valor",      alterar_valor),
        ItemMenu("5", "Pesquisar valor",    pesquisar_valor),
        ItemMenu("6", "Excluir específico", excluir_especifico),
        ItemMenu("7", "Excluir o último",   excluir_ultimo),
        ItemMenu("0", "Sair",              sair, encerra=True),
    ]
