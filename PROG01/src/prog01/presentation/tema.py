"""Tema visual da interface — paleta e estilos nomeados (base reutilizável)."""
from __future__ import annotations

from rich.theme import Theme

#: Nome do programa — exibido no banner e usado como título da janela.
NOME_APP = "PROG01 · Lista Simplesmente Encadeada"

#: Subtítulo de contexto exibido sob o nome no banner.
SUBTITULO = "Grafos Aplicados à Computação — UVA"

#: Paleta de estilos nomeados. Centralizar a identidade visual aqui mantém a
#: consistência e permite reaproveitar o tema entre os programas Python.
TEMA = Theme(
    {
        "marca": "bold #a78bfa",
        "subtitulo": "#94a3b8",
        "titulo": "bold #e2e8f0",
        "moldura": "#7c3aed",
        "opcao.tecla": "bold #22d3ee",
        "opcao.tecla.sair": "bold #fb7185",
        "opcao.texto": "#e2e8f0",
        "prompt": "bold #22d3ee",
        "sucesso": "bold #34d399",
        "erro": "bold #fb7185",
        "aviso": "bold #fbbf24",
        "info": "#94a3b8",
        "rotulo": "#94a3b8",
        "valor": "bold #e2e8f0",
        "destaque": "bold #22d3ee",
    }
)
