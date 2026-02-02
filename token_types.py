
class Token:
    def __init__(self, tipo, lexema, linea, columna):
        self.tipo = tipo
        self.lexema = lexema
        self.linea = linea
        self.columna = columna

    def __repr__(self):
        return f"Line {self.linea}, Col {self.columna} [{self.tipo}]: {self.lexema}"