"""Componentes visuais reutilizáveis da interface de console.

Construído sobre a biblioteca `rich`. Este módulo é a *base reutilizável* da
UI — o "menu padrão". Ao replicá-lo em outro programa, muda-se o conteúdo do
menu (em ``menu.py``), não o frame visual definido aqui.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass

from rich.align import Align
from rich.box import HEAVY, ROUNDED
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from prog03.presentation.tema import TEMA

_ICONE_SUCESSO = "✓"
_ICONE_ERRO = "✗"
_ICONE_AVISO = "!"
_ICONE_INFO = "·"


@dataclass(frozen=True)
class ItemMenu:
    """Uma opção de menu: a tecla, o rótulo e a ação a executar."""

    tecla: str
    rotulo: str
    acao: Callable[[], None]
    encerra: bool = False


class ConsoleUI:
    """Fachada de apresentação no terminal — todo o I/O visual passa por aqui."""

    def __init__(self, titulo_app: str, subtitulo: str) -> None:
        self._console = Console(theme=TEMA, highlight=False)
        self._titulo_app = titulo_app
        self._subtitulo = subtitulo
        self._console.set_window_title(titulo_app)

    # ---- tela -----------------------------------------------------------

    def limpar(self) -> None:
        self._console.clear()

    def cabecalho(self) -> None:
        corpo = Align.center(
            Text.assemble(
                (self._titulo_app, "marca"),
                "\n",
                (self._subtitulo, "subtitulo"),
            )
        )
        self._console.print(
            Panel(corpo, box=HEAVY, border_style="moldura", padding=(1, 4))
        )

    def menu(self, titulo: str, itens: Iterable[ItemMenu]) -> None:
        grade = Table.grid(padding=(0, 2))
        grade.add_column(justify="right")
        grade.add_column()
        for item in itens:
            estilo = "opcao.tecla.sair" if item.encerra else "opcao.tecla"
            grade.add_row(
                Text(item.tecla, style=estilo),
                Text(item.rotulo, style="opcao.texto"),
            )
        self._console.print(
            Panel(
                grade,
                title=Text(titulo, style="titulo"),
                title_align="left",
                box=ROUNDED,
                border_style="moldura",
                padding=(1, 3),
            )
        )

    def rodape_status(self, texto: str) -> None:
        self._console.print(Text(f"  {texto}", style="info"))

    def titulo_acao(self, texto: str) -> None:
        self._console.print(Text(f"\n  ▸ {texto}\n", style="titulo"))

    # ---- mensagens ------------------------------------------------------

    def sucesso(self, mensagem: str) -> None:
        self._console.print(
            Text.assemble((f"  {_ICONE_SUCESSO}  ", "sucesso"), (mensagem, "sucesso"))
        )

    def erro(self, mensagem: str) -> None:
        self._console.print(
            Text.assemble((f"  {_ICONE_ERRO}  ", "erro"), (mensagem, "erro"))
        )

    def aviso(self, mensagem: str) -> None:
        self._console.print(
            Text.assemble((f"  {_ICONE_AVISO}  ", "aviso"), (mensagem, "aviso"))
        )

    def info(self, mensagem: str) -> None:
        self._console.print(
            Text.assemble((f"  {_ICONE_INFO}  ", "info"), (mensagem, "info"))
        )

    # ---- tabela ---------------------------------------------------------

    def tabela_elementos(self, elementos: list[int]) -> None:
        tabela = Table(
            box=ROUNDED, border_style="moldura", expand=False, padding=(0, 2)
        )
        tabela.add_column("Posição", style="rotulo", justify="center")
        tabela.add_column("Valor", style="valor", justify="center")
        for posicao, valor in enumerate(elementos, start=1):
            tabela.add_row(str(posicao), str(valor))
        self._console.print(tabela)

    # ---- entrada --------------------------------------------------------

    def ler_opcao(self, teclas_validas: set[str]) -> str:
        while True:
            escolha = self._console.input(
                Text("\n  Escolha a opção: ", style="prompt")
            ).strip()
            if escolha in teclas_validas:
                return escolha
            self.erro(f"Opção '{escolha}' inválida — tente novamente.")

    def ler_inteiro(self, rotulo: str) -> int:
        while True:
            bruto = self._console.input(
                Text(f"  {rotulo}: ", style="prompt")
            ).strip()
            try:
                return int(bruto)
            except ValueError:
                self.erro(f"'{bruto}' não é um número inteiro válido.")

    def pausar(self) -> None:
        self._console.input(
            Text("\n  Pressione ENTER para continuar...", style="info")
        )

    def despedida(self) -> None:
        self.limpar()
        self.cabecalho()
        corpo = Align.center(
            Text(
                "Programa encerrado.\nObrigado por utilizar o PROG03!",
                style="destaque",
                justify="center",
            )
        )
        self._console.print(
            Panel(corpo, box=ROUNDED, border_style="moldura", padding=(1, 4))
        )
        self._console.input(
            Text("\n  Pressione ENTER para fechar a janela...", style="info")
        )
