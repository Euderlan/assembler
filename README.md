# Assembler — Montador Hack

Montador para programas em **Assembly Hack** (`.asm`), desenvolvido em Python, que traduz instruções Assembly para código binário (`.hack`) compatível com o **CPU Emulator do Nand2Tetris**.

O projeto implementa as duas etapas de desenvolvimento do assembler.

- **Etapa 1** traduz instruções A e C em programas sem símbolos. Essa versão está disponível na tag `etapa1`.
- **Etapa 2** resolve rótulos, variáveis e símbolos predefinidos por meio de duas passagens.

## Integrantes

- **Integrante 1:** Euderlan Freire da Silva Abreu — **Matrícula:** 20250071198
- **Integrante 2:** Yuram Almeida Santos — **Matrícula:** 20260060213

## Linguagem e Ambiente

- Python 3.10 ou superior.
- `pytest` para executar os testes automatizados.

## Funcionalidades

- Tradução de instruções A e C para código binário de 16 bits.
- Reconhecimento de comentários e espaços em branco.
- Implementação de tabela de símbolos.
- Suporte aos símbolos predefinidos:
  - Registradores `R0` até `R15`.
  - `SP`, `LCL`, `ARG`, `THIS` e `THAT`.
  - `SCREEN` e `KBD`.
- Reconhecimento de labels, como `(LOOP)` e `(END)`.
- Resolução de referências a labels, inclusive quando utilizadas antes de sua declaração.
- Alocação automática de endereços para variáveis, começando no endereço 16.
- Reutilização dos endereços atribuídos às variáveis.

## Como Executar

O montador dispensa uma etapa de build. Na raiz do projeto, execute o comando abaixo.

```bash
python -m main.assembler caminho/Prog.asm
```

O arquivo `.hack` será gerado no mesmo diretório do arquivo `.asm`, com o mesmo nome.

**Exemplo com `Max.asm`**

```bash
python -m main.assembler tests/fixtures/6/max/Max.asm
```

A saída será `Max.hack`, no mesmo diretório do arquivo de entrada.

## Como Executar os Testes

Na raiz do projeto, instale o `pytest` e execute a suíte.

```bash
python -m pip install pytest
python -m pytest -v
```

Os testes verificam:
- Codificação das instruções A e C.
- Funcionamento da tabela de símbolos.
- Registro e resolução de labels.
- Alocação e reutilização de variáveis.
- Reconhecimento dos símbolos predefinidos.
- Compatibilidade da saída com os programas oficiais `Max`, `Rect` e `Pong`.

### Resultados dos testes

Os 17 testes automatizados passaram com Python 3.13.11. Os sete programas abaixo foram executados pela linha de comando e seus arquivos `.hack` foram comparados linha a linha com os gerados pelo Assembler oficial do Nand2Tetris.

| Etapa | Programa | Comparação com o Assembler oficial | CPU Emulator oficial |
| --- | --- | --- | --- |
| 1 | `Add.asm` | Idêntico (6 instruções) | `RAM[0] = 5` |
| 1 | `MaxL.asm` | Idêntico (16 instruções) | — |
| 1 | `RectL.asm` | Idêntico (25 instruções) | — |
| 1 | `PongL.asm` | Idêntico (27.483 instruções) | — |
| 2 | `Max.asm` | Idêntico (16 instruções) | Com entradas 13 e 27, `RAM[2] = 27` |
| 2 | `Rect.asm` | Idêntico (25 instruções) | Com `RAM[0] = 16`, desenhou um retângulo de 16 × 16 pixels |
| 2 | `Pong.asm` | Idêntico (27.483 instruções) | — |

O travessão indica programas verificados pela comparação dos arquivos `.hack`. Os arquivos gerados por `Max`, `Rect` e `Pong` também coincidiram com os das respectivas versões sem símbolos. Os quatro programas da Etapa 1 foram validados novamente na versão da tag `etapa1`.

## Funcionamento da Etapa 2

O assembler utiliza duas passagens pelo código Assembly:

**Primeira passagem:**
- Percorre o arquivo `.asm`.
- Identifica os labels declarados entre parênteses.
- Registra seus endereços na tabela de símbolos.
- Conta somente as instruções que ocupam posições na memória ROM.

**Segunda passagem:**
- Traduz as instruções A e C.
- Resolve os símbolos utilizando a tabela de símbolos.
- Aloca endereços para variáveis ainda não registradas, começando em 16.
- Ignora as declarações de labels, pois elas não geram instruções binárias.

## Estrutura do Projeto

- `encoder/`: codificação das instruções Assembly.
- `parser/`: leitura e interpretação das instruções.
- `symbol_table/`: implementação da tabela de símbolos.
- `main/`: execução e lógica principal do assembler.
- `tests/`: testes automatizados e programas de referência.

## 🎥 Vídeo de Apresentação

**Link do vídeo** - https://youtu.be/q7Bq4OG0Rf8


