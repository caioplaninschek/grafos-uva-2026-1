"""Preparação do console do Windows para a interface rica.

Sem este ajuste, consoles Windows legados caem em uma página de código
(cp1252) que não cobre acentos, molduras nem ícones — e a renderização
falha. Configurar UTF-8 e habilitar sequências ANSI resolve isso de forma
estável em qualquer console Windows moderno.
"""
from __future__ import annotations

import sys


def preparar_terminal() -> None:
    """Configura o console para UTF-8 e habilita as sequências ANSI.

    Deve ser chamada o mais cedo possível, antes de qualquer saída na tela.
    É segura em qualquer plataforma e mesmo com a saída redirecionada.
    """
    if sys.platform == "win32":
        _configurar_console_windows()
    _reconfigurar_fluxos_utf8()


def _configurar_console_windows() -> None:
    """Define a página de código UTF-8 e liga o processamento de ANSI."""
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        # Página de código 65001 = UTF-8, para entrada e saída.
        kernel32.SetConsoleCP(65001)
        kernel32.SetConsoleOutputCP(65001)

        # Habilita o processamento de sequências ANSI no console de saída.
        enable_virtual_terminal_processing = 0x0004
        std_output_handle = -11
        handle = kernel32.GetStdHandle(std_output_handle)
        modo = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(modo)):
            kernel32.SetConsoleMode(
                handle, modo.value | enable_virtual_terminal_processing
            )
    except Exception:
        # Sem console (saída redirecionada) ou API indisponível: segue adiante.
        pass


def _reconfigurar_fluxos_utf8() -> None:
    """Reconfigura os fluxos padrão para UTF-8, quando possível."""
    for fluxo in (sys.stdin, sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
