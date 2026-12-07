class SymbolTable:
    def __init__(self):
        self.table = {}

    def addEntry(self, symbol: str, address: int):
        self.table[symbol] = address

    def contains(self, symbol: str) -> bool:
        return symbol in self.table

    def getAddress(self, symbol: str) -> int:
        if not self.contains(symbol):
            raise KeyError(f"Símbolo não encontrado: '{symbol}'")
        return self.table[symbol]
