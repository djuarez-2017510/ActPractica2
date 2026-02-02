from token_types import Token
from symbol_table import SymbolTable

class Lexer:
    def __init__(self, source_code):
        self.source = source_code
        self.pos = 0
        self.line = 1
        self.col = 1
        self.tokens = []
        self.symbol_table = SymbolTable()
        
        # Palabras reservadas detectadas en el codigo Java
        self.keywords = {
            "public", "class", "private", "static", "final", "double", "int", 
            "void", "new", "if", "else", "return", "this", "String", 
            "System", "out", "println"
        }

    def current_char(self):
        if self.pos < len(self.source):
            return self.source[self.pos]
        return None

    # Mirar el siguiente caracter sin avanzar 
    def peek(self):
        if self.pos + 1 < len(self.source):
            return self.source[self.pos + 1]
        return None

    def advance(self, steps=1):
        for _ in range(steps):
            if self.current_char() == '\n':
                self.line += 1
                self.col = 0
            self.pos += 1
            self.col += 1

    def tokenize(self):
        while self.pos < len(self.source):
            char = self.current_char()

            # 1. Ignorar espacios en blanco
            if char.isspace():
                self.advance()
                continue

            # 2. Manejo de Comentarios
            if char == '/':
                if self.peek() == '/': 
                    while self.current_char() != '\n' and self.current_char() is not None:
                        self.advance()
                    continue
                elif self.peek() == '*':
                    self.advance(2)
                    while True:
                        if self.current_char() is None: break
                        if self.current_char() == '*' and self.peek() == '/':
                            self.advance(2)
                            break
                        self.advance()
                    continue

            # 3. Identificadores y Palabras Clave
            if char.isalpha() or char == '_':
                start_col = self.col
                lexeme = ""
                while self.current_char() is not None and (self.current_char().isalnum() or self.current_char() == '_'):
                    lexeme += self.current_char()
                    self.advance()
                
                if lexeme in self.keywords:
                    self.tokens.append(Token("KEYWORD", lexeme, self.line, start_col))
                else:
                    self.tokens.append(Token("ID", lexeme, self.line, start_col))
                    self.symbol_table.add(lexeme)
                continue

            # 4. Numeros 
            if char.isdigit():
                start_col = self.col
                lexeme = ""
                while self.current_char() is not None and (self.current_char().isdigit() or self.current_char() == '.'):
                    lexeme += self.current_char()
                    self.advance()
                self.tokens.append(Token("NUMBER", lexeme, self.line, start_col))
                continue

            # 5. Cadenas de texto 
            if char == '"':
                start_col = self.col
                self.advance() 
                lexeme = ""
                while self.current_char() != '"':
                    if self.current_char() is None:
                        raise Exception("Error Lexico: Cadena no cerrada al final del archivo.")
                    lexeme += self.current_char()
                    self.advance()
                self.advance() # saltar cierre
                self.tokens.append(Token("STRING", lexeme, self.line, start_col))
                continue

            # 6. Operadores y Delimitadores 
            if char in "+-*/=<>!.,;(){}[]":
                start_col = self.col
                next_char = self.peek()
                
                # Detectar operadores de dos caracteres
                if char == '+' and next_char == '+':  
                    self.tokens.append(Token("SYMBOL", "++", self.line, start_col))
                    self.advance(2)
                elif char == '-' and next_char == '=': 
                    self.tokens.append(Token("SYMBOL", "-=", self.line, start_col))
                    self.advance(2)
                elif char == '<' and next_char == '=': 
                    self.tokens.append(Token("SYMBOL", "<=", self.line, start_col))
                    self.advance(2)
                else:
                    # Operador simple
                    self.tokens.append(Token("SYMBOL", char, self.line, start_col))
                    self.advance()
                continue

            
            raise Exception(f"Error Lexico Fatal: Caracter inesperado '{char}' en Linea {self.line}")

        return self.tokens, self.symbol_table