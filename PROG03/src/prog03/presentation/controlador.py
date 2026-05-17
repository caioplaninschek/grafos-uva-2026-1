"""Controlador da interface — orquestra o laço principal do menu."""
from __future__ import annotations

from prog03.application.lista_service import ListaService
from prog03.domain.erros import ErroDeDominio
from prog03.presentation.componentes import ConsoleUI
from prog03.presentation.menu import construir_itens
from prog03.presentation.tema import NOME_APP, SUBTITULO


class Controlador:
    """Liga a interface de console aos casos de uso da aplicação."""

    def __init__(self) -> None:
        self._ui      = ConsoleUI(NOME_APP, SUBTITULO)
        self._service = ListaService()
        self._itens   = construir_itens(self._ui, self._service)
        self._teclas  = {item.tecla for item in self._itens}

    def executar(self) -> None:
        while True:
            self._desenhar_menu()
            tecla = self._ui.ler_opcao(self._teclas)
            item  = next(i for i in self._itens if i.tecla == tecla)

            self._ui.limpar()
            self._ui.cabecalho()
            self._ui.titulo_acao(item.rotulo)
            try:
                item.acao()
            except ErroDeDominio as erro:
                self._ui.erro(str(erro))

            if item.encerra:
                return
            self._ui.pausar()

    def _desenhar_menu(self) -> None:
        self._ui.limpar()
        self._ui.cabecalho()
        self._ui.menu("MENU PRINCIPAL", self._itens)
        self._ui.rodape_status(
            f"Lista atual: {self._service.tamanho} elemento(s)."
        )
