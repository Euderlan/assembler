import pytest

from main.assembler import first_pass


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