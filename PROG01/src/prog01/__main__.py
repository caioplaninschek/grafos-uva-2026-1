"""PROG01 — Lista Simplesmente Encadeada.

Disciplina : Grafos Aplicados à Computação — UVA (2026.1)
Aluno      : Caio Parada Oliveira Planinschek
RA         : 1240205596

Ponto de entrada e raiz de composição. Instancia e conecta as camadas e
protege a execução: nenhuma falha fecha a janela de console sem explicação.
"""
from __future__ import annotations

import sys
import traceback


def main() -> int:
    """Inicia o programa e retorna o código de saída do processo."""
    from prog01.presentation.controlador import Controlador
    from prog01.presentation.terminal import preparar_terminal

    preparar_terminal()
    try:
        Controlador().executar()
        return 0
    except KeyboardInterrupt:
        print("\nExecução interrompida pelo usuário.")
        return 130
    except Exception:  # guard final: a janela não pode fechar sem explicação
        print("\n[ERRO INESPERADO] O programa encontrou uma falha:\n")
        traceback.print_exc()
        input("\nPressione ENTER para sair...")
        return 1


if __name__ == "__main__":
    sys.exit(main())
