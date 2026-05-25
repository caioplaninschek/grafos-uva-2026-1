# PROG05 — Árvore Binária de Busca

**Disciplina:** Grafos Aplicados à Computação — UVA (2026.1)
**Aluno:** Caio Parada Oliveira Planinschek
**RA:** 1240205596

## Sobre o programa

Implementação de uma **Árvore Binária de Busca (BST)** em Python. Cada nó tem
no máximo dois filhos; para todo nó *v*, as chaves da subárvore esquerda são
menores que `v.valor` e as da subárvore direita são maiores. Duplicatas são
rejeitadas.

O exercício do slide pede o programa em C; aqui foi adaptado para Python,
mantendo o mesmo padrão arquitetural dos PROG01/PROG03 (3 camadas, UI rich,
build standalone via PyInstaller).

## Arquitetura (Clean Architecture — 3 camadas)

```
presentation/  ──►  application/  ──►  domain/
(UI, menu)          (ArvoreService)    (BST, No)
```

## Como executar (professor)

1. Dar duplo clique em `PROG05.exe`

Nenhuma instalação necessária — Python e bibliotecas estão embutidos.

## Como executar (desenvolvimento)

Pré-requisitos: Python 3.12+

```bash
pip install -e .[dev]
python -m prog05

# Testes
pytest

# Gerar executável standalone
build.bat
```

## Menu

```
1- Inserir
2- Imprimir (em-ordem)
3- Mostrar árvore (hierárquica)
4- Buscar
5- Excluir
0- Sair
```

## Exemplo de uso (árvore do slide)

Inserir na ordem `40, 20, 60, 10, 30, 50, 70`:

```
40
├── L: 20
│   ├── L: 10
│   └── R: 30
└── R: 60
    ├── L: 50
    └── R: 70

Imprimir (em-ordem): 10 → 20 → 30 → 40 → 50 → 60 → 70
```

## Operações implementadas

| Operação    | Complexidade média | Pior caso |
|-------------|--------------------|-----------|
| Inserir     | O(log n)           | O(n)      |
| Buscar      | O(log n)           | O(n)      |
| Excluir     | O(log n)           | O(n)      |
| Em-ordem    | O(n)               | O(n)      |

A exclusão cobre os 3 casos clássicos: folha, nó com 1 filho, e nó com 2
filhos (substituído pelo sucessor in-order — menor da subárvore direita).

## Notas

- A interface visual segue o padrão dos PROG01/PROG03 (mesma base `tema.py`,
  `componentes.py`, `terminal.py`).
- O executável `--onefile` pode gerar falso-positivo em antivírus
  (comportamento normal do PyInstaller — é o runtime Python embutido).
