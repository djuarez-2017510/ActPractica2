
class SymbolTable:
    def __init__(self):
        self.symbols = {}

    def add(self, name):
        # Solo agregamos el identificador si no existe ya
        if name not in self.symbols:
            self.symbols[name] = "Identifier"

    def __repr__(self):
        if not self.symbols:
            return "Tabla vacía."
        return "\n".join([f"Variable: {k}" for k in self.symbols.keys()])