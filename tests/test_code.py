import pytest

from encoder.code import Code
from parser.parser import Parser


def test_code_tables_and_synonyms():
    assert Code.dest("MD") == "011"
    assert Code.dest("DM") == "011"
    assert Code.dest("AMD") == "111"
    assert Code.dest("ADM") == "111"
    assert Code.comp("D+1") == "0011111"
    assert Code.comp("M+1") == "1110111"
    assert Code.jump("JGT") == "001"
    assert Code.c_instruction("MD", "M+1", "") == "1111110111011000"


def test_a_instruction():
    assert Code.a_instruction(0) == "0000000000000000"
    assert Code.a_instruction(21) == "0000000000010101"
    with pytest.raises(ValueError):
        Code.a_instruction(32768)


def test_parser_strips_comments_and_whitespace(tmp_path):
    asm = tmp_path / "Sample.asm"
    asm.write_text(
        "// comentário inicial\n"
        "\n"
        "  @21   // inline comment\n"
        "  MD = M + 1 ; JGT\n",
        encoding="utf-8",
    )

    p = Parser(str(asm))
    assert p.hasMoreInstructions()
    p.advance()
    assert p.instructionType() == "A_INSTRUCTION"
    assert p.symbol() == "21"

    assert p.hasMoreInstructions()
    p.advance()
    assert p.instructionType() == "C_INSTRUCTION"
    assert p.dest() == "MD"
    assert p.comp() == "M+1"
    assert p.jump() == "JGT"
    assert not p.hasMoreInstructions()