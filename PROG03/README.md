# PROG03 — Lista Circular Simplesmente Encadeada

**Disciplina:** Grafos Aplicados à Computação — UVA (2026.1)
**Aluno:** Caio Parada Oliveira Planinschek
**RA:** 1240205596

## Sobre o programa

Implementação de uma Lista Circular Simplesmente Encadeada em Python. O último nó
aponta de volta para o primeiro, formando um anel. O programa permite adicionar,
remover e pesquisar valores numéricos com interface de console colorida.

## Arquitetura (Clean Architecture — 3 camadas)

```
presentation/  ──►  application/  ──►  domain/
(UI, menu)          (ListaService)      (Lista, Nó)
```

## Como executar (professor)

1. Dar duplo clique em `PROG03.exe`

Nenhuma instalação necessária — Python e bibliotecas estão embutidos.

## Como executar (desenvolvimento)

Pré-requisitos: Python 3.12+

```bash
pip install -e .[dev]
python -m prog03

# Testes
pytest

# Gerar executável standalone
build.bat
```

## Menu

```
1- Adicionar
2- Excluir o primeiro
3- Mostra lista
4- Alterar valor
5- Pesquisar valor
6- Excluir especifico
7- Excluir o ultimo
0- Sair
```

## Notas

- A interface visual é idêntica ao PROG01 (mesma base `tema.py`/`componentes.py`).
- O executável `--onefile` pode gerar falso-positivo em antivírus
  (comportamento normal do PyInstaller — é o runtime Python embutido).
