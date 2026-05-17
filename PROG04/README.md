# PROG04 — Lista Circular Duplamente Encadeada

**Disciplina:** Grafos Aplicados à Computação — UVA (2026.1)
**Aluno:** Caio Parada Oliveira Planinschek
**RA:** 1240205596

## Sobre o programa

Implementação de uma Lista Circular Duplamente Encadeada em Java. O programa
cadastra produtos (`código`, `preço`, `quantidade`), aplica uma taxa de desconto
a todos e gera um relatório de estoque.

## Arquitetura (Clean Architecture — 3 camadas)

```
presentation/  ──►  application/  ──►  domain/
(UI, menu)          (ListaService)      (Lista, Produto, Nó)
```

## Como executar (professor)

1. Descompactar `PROG04.zip`
2. Abrir a pasta `PROG04/`
3. Dar duplo clique em `PROG04.exe`

## Como executar (desenvolvimento)

```bash
mvn compile exec:java
mvn test
build.bat   # gera dist/PROG04.zip
```

## Menu

```
|1| Cadastrar produto
|2| Definir taxa de desconto
|3| Processar e exibir relatório
|4| Exibir lista
|0| Sair
```

## Relatório

- Por produto: código + preço final em estoque (preço × quantidade com desconto)
- Total de produtos com quantidade > 5000 unidades
