"""Preparação do console do Windows para a interface rica."""
from __future__ import annotations

import sys


def preparar_terminal() -> None:
    if sys.platform == "win32":
        _configurar_console_windows()
    _reconfigurar_fluxos_utf8()


def _configurar_console_windows() -> None:
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleCP(65001)
        kernel32.SetConsoleOutputCP(65001)

        enable_virtual_terminal_processing = 0x0004
        std_output_handle = -11
        handle = kernel32.GetStdHandle(std_output_handle)
        modo = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(modo)):
            kernel32.SetConsoleMode(
                handle, modo.value | enable_virtual_terminal_processing
            )
    except Exception:
        pass


def _reconfigurar_fluxos_utf8() -> None:
    for fluxo in (sys.stdin, sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
