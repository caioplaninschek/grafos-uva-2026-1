# Grafos Aplicados à Computação — PROG01 a PROG05

**Disciplina:** Grafos Aplicados à Computação — UVA, 2026.1  
**Aluno:** Caio Parada Oliveira Planinschek — RA 1240205596

Cinco exercícios de estruturas de dados encadeadas e árvores, reescritos com arquitetura limpa e
entregáveis standalone para o professor (clica e roda, sem instalar nada).

---

## Programas

| Programa | Estrutura de dados                   | Linguagem | Domínio                     |
|----------|--------------------------------------|-----------|-----------------------------|
| PROG01   | Lista Simplesmente Encadeada         | Python    | Valores numéricos           |
| PROG02   | Lista Duplamente Encadeada           | Java      | Entidade `Produto`          |
| PROG03   | Lista Circular Simplesmente Encadeada| Python    | Valores numéricos           |
| PROG04   | Lista Circular Duplamente Encadeada  | Java      | `Produto` + relatório       |
| PROG05   | Árvore Binária de Busca              | Python    | Valores numéricos           |

---

## Arquitetura

Cada programa segue **Clean Architecture pragmática com 3 camadas**:

```
domain/        → estrutura encadeada + entidade (zero dependências externas)
application/   → casos de uso / serviço de aplicação
presentation/  → controlador, menu, renderizador de UI
```

A regra de dependência é respeitada: `presentation → application → domain`.  
Não há camada `infrastructure` pois todos os programas são 100% em memória.

---

## Como rodar o executável standalone (o que o professor recebe)

### Python — PROG01, PROG03 e PROG05

1. Baixe `dist/PROG01.exe` (ou `PROG03.exe`, `PROG05.exe`).
2. Dê duplo clique. Não requer Python instalado.

### Java — PROG02 e PROG04

1. Baixe e descompacte `dist/PROG02.zip` (ou `PROG04.zip`).
2. Dentro da pasta extraída, dê duplo clique em `PROG02.exe` (ou `PROG04.exe`).  
   O JRE está embutido — não requer Java instalado.

> **Nota:** Os ZIPs não estão no repositório (gerados localmente via `build.bat`).
> Veja a seção *Build* abaixo para regenerá-los.

---

## Como rodar em modo desenvolvimento

### Python (PROG01 / PROG03 / PROG05)

```bash
cd PROG01          # ou PROG03 ou PROG05
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
python -m prog01   # ou prog03 ou prog05
```

Testes:

```bash
pytest
```

### Java (PROG02 / PROG04)

```bash
cd PROG02          # ou PROG04
mvn compile exec:java
```

Testes:

```bash
mvn test
```

---

## Build do executável standalone

```bash
cd PROG01   # ou PROG02, PROG03, PROG04, PROG05
build.bat
```

Saída:
- Python → `dist/PROG0X.exe`
- Java   → `dist/PROG0X.zip` (descompactar e clicar no `.exe` interno)
