class SymbolTable:
    def __init__(self):
        self.table = {}

        # Registradores R0 até R15
        for i in range(16):
            self.addEntry(f"R{i}", i)

        # Símbolos predefinidos
        predefined_symbols = {
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
            "SCREEN": 16384,
            "KBD": 24576,
        }

        for symbol, address in predefined_symbols.items():
            self.addEntry(symbol, address)

    def addEntry(self, symbol: str, address: int):
        self.table[symbol] = address

    def contains(self, symbol: str) -> bool:
        return symbol in self.table

    def getAddress(self, symbol: str) -> int:
        if not self.contains(symbol):
            raise KeyError(f"Símbolo não encontrado: '{symbol}'")
        return self.table[symbol]