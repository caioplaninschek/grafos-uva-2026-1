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
from rich.text import Text
from rich.tree import Tree

from prog05.domain.arvore_binaria_de_busca import EstruturaArvore
from prog05.presentation.tema import TEMA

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
        from rich.table import Table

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

    # ---- exibição da árvore --------------------------------------------

    def lista_em_ordem(self, valores: list[int]) -> None:
        """Imprime as chaves em-ordem como uma sequência inline: 10 → 20 → 30."""
        if not valores:
            self.aviso("A árvore está vazia.")
            return
        pecas: list[tuple[str, str]] = []
        for indice, valor in enumerate(valores):
            if indice > 0:
                pecas.append(("  →  ", "info"))
            pecas.append((str(valor), "valor"))
        self._console.print(Text.assemble("  ", *pecas))

    def caminho_algoritmo(self, titulo: str, caminho: list[int]) -> None:
        """Exibe graficamente o caminho percorrido pelo algoritmo na BST."""
        if not caminho:
            self.info(f"{titulo}: (operou diretamente na raiz / árvore vazia)")
            return
        pecas: list[tuple[str, str]] = []
        for indice, valor in enumerate(caminho):
            if indice > 0:
                pecas.append((" → ", "caminho.seta"))
            pecas.append((str(valor), "caminho.no"))
        
        self._console.print(
            Text.assemble(
                (f"  {_ICONE_INFO}  {titulo}: ", "info"),
                *pecas
            )
        )

    def arvore_hierarquica(self, estrutura: EstruturaArvore | None) -> None:
        """Renderiza a árvore como um diagrama vertical rico e estruturado."""
        if estrutura is None:
            self.aviso("A árvore está vazia.")
            return
        raiz_valor, esquerda, direita = estrutura
        raiz_tree = Tree(
            Text.assemble(
                (" raiz ", "arvore.raiz_tag"),
                (" ", "default"),
                (str(raiz_valor), "arvore.raiz"),
            ),
            guide_style="moldura",
        )
        
        if esquerda is not None or direita is not None:
            self._adicionar_subarvore(raiz_tree, esquerda, "Esq", "arvore.esquerda")
            self._adicionar_subarvore(raiz_tree, direita, "Dir", "arvore.direita")
            
        self._console.print(
            Panel(
                raiz_tree,
                border_style="moldura",
                box=ROUNDED,
                padding=(1, 3),
            )
        )

    def _adicionar_subarvore(
        self,
        pai: Tree,
        sub: EstruturaArvore | None,
        lado: str,
        estilo_lado: str,
    ) -> None:
        seta = "◀" if lado == "Esq" else "▶"
        if sub is None:
            rotulo = Text.assemble(
                (f"{seta} {lado}: ", estilo_lado),
                ("(vazio)", "arvore.vazio"),
            )
            pai.add(rotulo)
            return

        valor, esquerda, direita = sub
        rotulo = Text.assemble(
            (f"{seta} {lado}: ", estilo_lado),
            (str(valor), "arvore.valor"),
        )
        filho = pai.add(rotulo)
        
        if esquerda is not None or direita is not None:
            self._adicionar_subarvore(filho, esquerda, "Esq", "arvore.esquerda")
            self._adicionar_subarvore(filho, direita, "Dir", "arvore.direita")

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
                "Programa encerrado.\nObrigado por utilizar o PROG05!",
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
