# PROG01 — Lista Simplesmente Encadeada

> Exercício da disciplina **Grafos Aplicados à Computação** — UVA, 2026.1

| | |
|---|---|
| **Aluno** | Caio Parada Oliveira Planinschek |
| **RA** | 1240205596 |
| **Linguagem** | Python 3.12+ |
| **Programa** | PROG01 |

## Sobre

Programa de console que opera uma **Lista Linear Simplesmente Encadeada** de
valores inteiros, com inserção, remoção, consulta e exibição acessíveis por um
menu interativo.

O exercício foi proposto originalmente em linguagem C; esta é uma reescrita em
Python com arquitetura e empacotamento de nível profissional.

## Como executar (entrega)

O programa é distribuído como um **executável único**: basta dar duplo-clique em
`PROG01.exe`. Não é necessário instalar Python nem qualquer dependência — o
interpretador e as bibliotecas vão embutidos no executável.

## Arquitetura

O código segue **Clean Architecture** com organização *Package by Layer*. A
regra de dependência é respeitada — o código-fonte só aponta para dentro:

```
presentation  ->  application  ->  domain
```

| Camada | Responsabilidade |
|---|---|
| `domain` | O nó, a lista encadeada e suas operações puras. Sem entrada/saída. |
| `application` | `ListaService` — casos de uso que orquestram o domínio. |
| `presentation` | Interface de console (`rich`): tema, componentes, menu, controlador. |
| `__main__.py` | Raiz de composição: conecta as camadas e protege a execução. |

## Desenvolvimento

Requer Python 3.12+.

```bash
pip install -e .[dev]   # instala rich, pytest e pyinstaller
python -m prog01        # executa em modo de desenvolvimento
pytest                  # roda os testes da camada de domínio
```

## Build do executável

```bash
build.bat
```

Gera `dist/PROG01.exe`. O `--onefile` do PyInstaller pode ter partida levemente
mais lenta (extrai em diretório temporário) e, eventualmente, gerar
falso-positivo de antivírus — comportamento conhecido da ferramenta.

## Estrutura

```
PROG01/
├── src/prog01/
│   ├── domain/         # No, ListaSimplesmenteEncadeada, erros
│   ├── application/    # ListaService
│   ├── presentation/   # tema, componentes, menu, controlador
│   └── __main__.py     # raiz de composição
├── tests/              # testes pytest do domínio
├── build.bat
└── pyproject.toml
```
