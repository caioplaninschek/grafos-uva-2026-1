"""Tema visual da interface — paleta e estilos nomeados (base reutilizável)."""
from __future__ import annotations

from rich.theme import Theme

NOME_APP  = "PROG05 · Árvore Binária de Busca"
SUBTITULO = "Grafos Aplicados à Computação — UVA"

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
        "arvore.raiz": "bold #c084fc",
        "arvore.raiz_tag": "bold #ffffff on #7c3aed",
        "arvore.esquerda": "bold #34d399",
        "arvore.direita": "bold #60a5fa",
        "arvore.vazio": "italic #475569",
        "arvore.valor": "bold #f8fafc",
        "caminho.no": "bold #22d3ee",
        "caminho.seta": "#94a3b8",
    }
)
