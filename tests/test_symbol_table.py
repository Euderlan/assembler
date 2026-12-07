import pytest

from symbol_table import SymbolTable


def test_predefined_registers():
    table = SymbolTable()

    for i in range(16):
        assert table.contains(f"R{i}")
        assert table.getAddress(f"R{i}") == i


def test_predefined_symbols():
    table = SymbolTable()

    expected_symbols = {
        "SP": 0,
        "LCL": 1,
        "ARG": 2,
        "THIS": 3,
        "THAT": 4,
        "SCREEN": 16384,
        "KBD": 24576,
    }

    for symbol, address in expected_symbols.items():
        assert table.contains(symbol)
        assert table.getAddress(symbol) == address


def test_add_entry():
    table = SymbolTable()

    table.addEntry("LOOP", 10)

    assert table.contains("LOOP")
    assert table.getAddress("LOOP") == 10


def test_get_address_of_unknown_symbol():
    table = SymbolTable()

    with pytest.raises(KeyError):
        table.getAddress("UNKNOWN")