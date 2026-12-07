import pytest
import shutil
from pathlib import Path

from main.assembler import first_pass, second_pass, assemble


def test_first_pass_registers_labels(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "@R0\n"
        "D=M\n"
        "(LOOP)\n"
        "@LOOP\n"
        "0;JMP\n",
        encoding="utf-8",
    )

    table = first_pass(str(asm_file))

    assert table.contains("LOOP")
    assert table.getAddress("LOOP") == 2


def test_first_pass_does_not_count_labels(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "(START)\n"
        "(LOOP)\n"
        "@R0\n"
        "D=M\n"
        "(END)\n",
        encoding="utf-8",
    )

    table = first_pass(str(asm_file))

    assert table.getAddress("START") == 0
    assert table.getAddress("LOOP") == 0
    assert table.getAddress("END") == 2


def test_first_pass_rejects_duplicate_labels(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "(LOOP)\n"
        "@R0\n"
        "(LOOP)\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Símbolo já definido"):
        first_pass(str(asm_file))


def test_second_pass_resolves_labels(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "@R0\n"
        "D=M\n"
        "(LOOP)\n"
        "@LOOP\n"
        "0;JMP\n",
        encoding="utf-8",
    )

    table = first_pass(str(asm_file))
    output = second_pass(str(asm_file), table)

    lines = output.read_text(encoding="utf-8").splitlines()

    assert lines[2] == "0000000000000010"
    assert len(lines) == 4


def test_second_pass_allocates_variables_from_16(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "@i\n"
        "M=1\n"
        "@sum\n"
        "M=0\n",
        encoding="utf-8",
    )

    table = first_pass(str(asm_file))
    output = second_pass(str(asm_file), table)

    lines = output.read_text(encoding="utf-8").splitlines()

    assert lines[0] == "0000000000010000"
    assert lines[2] == "0000000000010001"
    assert table.getAddress("i") == 16
    assert table.getAddress("sum") == 17


def test_second_pass_reuses_variable_address(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "@counter\n"
        "M=1\n"
        "@counter\n"
        "M=M+1\n",
        encoding="utf-8",
    )

    table = first_pass(str(asm_file))
    output = second_pass(str(asm_file), table)

    lines = output.read_text(encoding="utf-8").splitlines()

    assert lines[0] == "0000000000010000"
    assert lines[2] == "0000000000010000"
    assert table.getAddress("counter") == 16


def test_assemble_numeric_addresses_and_predefined_symbols(tmp_path):
    asm_file = tmp_path / "Test.asm"

    asm_file.write_text(
        "@2\n"
        "@SP\n"
        "@SCREEN\n"
        "@KBD\n",
        encoding="utf-8",
    )

    output = assemble(str(asm_file))
    lines = output.read_text(encoding="utf-8").splitlines()

    assert lines == [
        "0000000000000010",
        "0000000000000000",
        "0100000000000000",
        "0110000000000000",
    ]


@pytest.mark.parametrize(
    "program",
    ["max", "rect", "pong"],
)
def test_assemble_official_programs(program, tmp_path):
    fixtures_dir = Path(__file__).parent / "fixtures" / "6" / program

    source = fixtures_dir / f"{program.capitalize()}.asm"
    reference = fixtures_dir / f"{program.capitalize()}L.hack"

    asm_copy = tmp_path / source.name
    shutil.copyfile(source, asm_copy)

    output = assemble(str(asm_copy))

    generated_lines = output.read_text(encoding="utf-8").splitlines()
    reference_lines = reference.read_text(encoding="utf-8").splitlines()

    assert generated_lines == reference_lines