import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from encoder.code import Code
from parser import Parser
from symbol_table import SymbolTable


def first_pass(input_path: str) -> SymbolTable:
    src_path = Path(input_path)

    if not src_path.exists():
        raise FileNotFoundError(f"Arquivo de entrada não encontrado: {src_path}")

    parser = Parser(str(src_path))
    symbol_table = SymbolTable()
    rom_address = 0

    while parser.hasMoreInstructions():
        parser.advance()
        inst_type = parser.instructionType()

        if inst_type == "L_INSTRUCTION":
            label = parser.symbol()

            if symbol_table.contains(label):
                raise ValueError(f"Símbolo já definido: '{label}'")

            symbol_table.addEntry(label, rom_address)
        else:
            rom_address += 1

    return symbol_table


def second_pass(input_path: str, symbol_table: SymbolTable) -> Path:
    src_path = Path(input_path)

    if not src_path.exists():
        raise FileNotFoundError(f"Arquivo de entrada não encontrado: {src_path}")

    out_path = src_path.with_suffix(".hack")
    parser = Parser(str(src_path))
    next_variable_address = 16

    with open(out_path, "w", encoding="utf-8") as out:
        while parser.hasMoreInstructions():
            parser.advance()
            inst_type = parser.instructionType()

            if inst_type == "A_INSTRUCTION":
                raw_symbol = parser.symbol()

                if raw_symbol.isdigit():
                    address = int(raw_symbol)
                else:
                    if not symbol_table.contains(raw_symbol):
                        symbol_table.addEntry(raw_symbol, next_variable_address)
                        next_variable_address += 1

                    address = symbol_table.getAddress(raw_symbol)

                out.write(Code.a_instruction(address) + "\n")

            elif inst_type == "C_INSTRUCTION":
                bits = Code.c_instruction(
                    dest=parser.dest(),
                    comp=parser.comp(),
                    jump=parser.jump(),
                )
                out.write(bits + "\n")

            elif inst_type == "L_INSTRUCTION":
                continue

    return out_path


def assemble(input_path: str) -> Path:
    symbol_table = first_pass(input_path)
    return second_pass(input_path, symbol_table)


def main():
    if len(sys.argv) != 2:
        print("Uso: python -m main.assembler <caminho/Prog.asm>")
        sys.exit(1)

    output = assemble(sys.argv[1])
    print(f"Gerado: {output}")


if __name__ == "__main__":
    main()