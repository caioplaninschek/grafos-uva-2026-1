# PROG02 — Lista Duplamente Encadeada

**Disciplina:** Grafos Aplicados à Computação — UVA (2026.1)
**Aluno:** Caio Parada Oliveira Planinschek
**RA:** 1240205596

## Sobre o programa

Implementação de uma Lista Linear Duplamente Encadeada em Java. O programa
permite inserir e excluir produtos (código + nome) e exibir a lista com interface
de console colorida.

## Arquitetura (Clean Architecture — 3 camadas)

```
presentation/  ──►  application/  ──►  domain/
(UI, menu)          (ListaService)      (Lista, Produto, Nó)
```

A regra de dependência é respeitada: nenhuma camada referencia a de cima.

## Como executar (professor)

1. Descompactar `PROG02.zip`
2. Abrir a pasta `PROG02/`
3. Dar duplo clique em `PROG02.exe`

Nenhuma instalação de Java ou dependência necessária — o runtime está embutido.

## Como executar (desenvolvimento)

Pré-requisitos: JDK 24 + Maven 3.9+

```bash
# Executar em modo dev
mvn compile exec:java

# Rodar testes
mvn test

# Gerar executável standalone
build.bat
```

## Menu

```
|0| Sair
|1| Inserir produto
|2| Excluir produto
|3| Exibir lista
```

## Notas

- O executável standalone é gerado com `jpackage --type app-image`, que embute
  o JRE completo. Tamanho esperado do ZIP: ~60–80 MB.
- Em modo dev, garanta um terminal com suporte a UTF-8 e sequências ANSI
  (Windows Terminal, VS Code terminal, ou PowerShell moderno).
