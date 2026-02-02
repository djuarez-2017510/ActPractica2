from lexer import Lexer
import os

NOMBRE_ARCHIVO = "codigo.txt"

def cargar_codigo(ruta):
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            return archivo.read()
    except FileNotFoundError:
        print(f"Error: No se encontró '{ruta}'. Asegúrate de crearlo en la misma carpeta.")
        exit()

if __name__ == "__main__":
    print(f"--- Leyendo archivo: {NOMBRE_ARCHIVO} ---\n")
    
    contenido = cargar_codigo(NOMBRE_ARCHIVO)
    
    try:
        lexer = Lexer(contenido)
        tokens, tabla = lexer.tokenize()
        
        print("=== LISTA DE TOKENS ===")
        for t in tokens:
            print(t)
            
        print("\n=== TABLA DE SIMBOLOS (Identificadores) ===")
        print(tabla)

    except Exception as e:
        print(f"\n[!] EL PROGRAMA SE DETUVO: {e}")