# Assembler — Montador Hack (Etapa 1)

Montador para programas em **Assembly Hack** (`.asm`) sem símbolos, gerando arquivos binários `.hack` compatíveis com o CPU Emulator do Nand2Tetris.

## Integrantes
- **Integrante 1:** Euderlan Freire da Silva Abreu — **Matrícula:** 20250071198
- **Integrante 2:** Yuram Almeida Santos — **Matrícula:** 20260060213


## Linguagem e Ambiente
- Python 3.10+

## Como Executar (Etapa 1)
```bash
python -m main.assembler caminho/Prog.asm

# Assembler — Montador Hack (Etapa 2)

Montador para programas em **Assembly Hack** (`.asm`), desenvolvido em Python, que traduz instruções Assembly para código binário (`.hack`) compatível com o **CPU Emulator do Nand2Tetris**.

O projeto implementa as duas etapas de desenvolvimento do assembler:
- **Etapa 1:** tradução de instruções A e C sem resolução de símbolos.
- **Etapa 2:** resolução de símbolos, labels e variáveis por meio de duas passagens.

## Integrantes

- **Integrante 1:** Euderlan Freire da Silva Abreu — **Matrícula:** 20250071198
- **Integrante 2:** Yuram Almeida Santos — **Matrícula:** 20260060213

## Linguagem e Ambiente

- Python 3.10+
- pytest (para execução dos testes automatizados)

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

Na raiz do projeto, execute:

```bash
python -m main.assembler caminho/Prog.asm
```

O arquivo `.hack` será gerado no mesmo diretório do arquivo `.asm`, com o mesmo nome.

**Exemplo:**

```bash
python -m main.assembler tests/fixtures/6/max/Max.asm
```

A saída será `Max.hack`, no mesmo diretório do arquivo de entrada.

## Como Executar os Testes

Para executar todos os testes automatizados:

```bash
python -m pytest -v
```

Os testes verificam:
- Codificação das instruções A e C.
- Funcionamento da tabela de símbolos.
- Registro e resolução de labels.
- Alocação e reutilização de variáveis.
- Reconhecimento dos símbolos predefinidos.
- Compatibilidade da saída com os programas oficiais `Max`, `Rect` e `Pong`.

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
