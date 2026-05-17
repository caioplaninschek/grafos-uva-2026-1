"""Menu do PROG01 — define as opções específicas deste programa.

A base reutilizável (``ConsoleUI``, ``ItemMenu``) vive em ``componentes``.
Aqui apenas se declaram as opções do menu e suas ações: é a "pequena
alteração" que distingue um programa do outro.
"""
from __future__ import annotations

from prog01.application.lista_service import ListaService
from prog01.presentation.componentes import ConsoleUI, ItemMenu


def construir_itens(ui: ConsoleUI, service: ListaService) -> list[ItemMenu]:
    """Monta as opções do menu, ligando cada uma à sua ação."""

    def inserir_inicio() -> None:
        valor = ui.ler_inteiro("Valor a inserir no início")
        service.inserir_inicio(valor)
        ui.sucesso(f"Valor {valor} inserido no início da lista.")

    def inserir_fim() -> None:
        valor = ui.ler_inteiro("Valor a inserir no fim")
        service.inserir_fim(valor)
        ui.sucesso(f"Valor {valor} inserido no fim da lista.")

    def inserir_em_ponto() -> None:
        if service.esta_vazia():
            ui.info("A lista está vazia — o valor será o primeiro elemento.")
        valor = ui.ler_inteiro("Valor a inserir")
        limite = service.tamanho + 1
        posicao = ui.ler_inteiro(f"Posição (1 a {limite})")
        service.inserir_em(valor, posicao)
        ui.sucesso(f"Valor {valor} inserido na posição {posicao}.")

    def remover_inicio() -> None:
        valor = service.remover_inicio()
        ui.sucesso(f"Valor {valor} removido do início da lista.")

    def remover_fim() -> None:
        valor = service.remover_fim()
        ui.sucesso(f"Valor {valor} removido do fim da lista.")

    def remover_em_ponto() -> None:
        if service.esta_vazia():
            ui.aviso("A lista está vazia — não há o que remover.")
            return
        posicao = ui.ler_inteiro(f"Posição a remover (1 a {service.tamanho})")
        valor = service.remover_em(posicao)
        ui.sucesso(f"Valor {valor} removido da posição {posicao}.")

    def exibir() -> None:
        elementos = service.elementos()
        if not elementos:
            ui.aviso("A lista está vazia.")
            return
        ui.info(f"A lista possui {len(elementos)} elemento(s):")
        ui.tabela_elementos(elementos)

    def consultar() -> None:
        if service.esta_vazia():
            ui.aviso("A lista está vazia — não há o que consultar.")
            return
        valor = ui.ler_inteiro("Valor a consultar")
        posicao = service.consultar(valor)
        if posicao is None:
            ui.aviso(f"Valor {valor} não encontrado na lista.")
        else:
            ui.sucesso(f"Valor {valor} encontrado na posição {posicao}.")

    def liberar() -> None:
        if service.esta_vazia():
            ui.aviso("A lista já está vazia.")
            return
        liberados = service.liberar()
        ui.sucesso(f"{liberados} elemento(s) liberado(s) — a lista está vazia.")

    def sair() -> None:
        ui.despedida()

    return [
        ItemMenu("1", "Inserir no início da lista", inserir_inicio),
        ItemMenu("2", "Inserir no fim da lista", inserir_fim),
        ItemMenu("3", "Inserir em um ponto da lista", inserir_em_ponto),
        ItemMenu("4", "Remover do início da lista", remover_inicio),
        ItemMenu("5", "Remover do fim da lista", remover_fim),
        ItemMenu("6", "Remover de um ponto da lista", remover_em_ponto),
        ItemMenu("7", "Exibir elementos da lista", exibir),
        ItemMenu("8", "Consultar elemento", consultar),
        ItemMenu("9", "Liberar os elementos da lista", liberar),
        ItemMenu("0", "Sair", sair, encerra=True),
    ]
