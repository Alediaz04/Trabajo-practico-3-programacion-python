# Escriba una función en Python que reciba como parámetro una frase y 1
# carácter, y devuelva si ese carácter se encuentra dentro de la frase. Además de
# ello, la función debe poder indicar la cantidad de palabras que hay en la frase.

def analizar_frase(frase, caracter):
    
    if not isinstance(caracter, str) or len(caracter) != 1:
        raise ValueError("El parámetro 'caracter' debe ser una cadena de un solo carácter.")

   
    frase_normalizada = frase.lower()
    caracter_normalizado = caracter.lower()

    
    esta = caracter_normalizado in frase_normalizada

    
    palabras = frase.strip().split()
    cantidad_palabras = len(palabras)

    return esta, cantidad_palabras



frase = input("Ingrese una frase: ")
caracter = input("Ingrese un carácter a buscar: ")

try:
    resultado = analizar_frase(frase, caracter)
    print(f"¿El carácter está en la frase? {resultado[0]}")
    print(f"Cantidad de palabras en la frase: {resultado[1]}")
except ValueError as e:
    print("Error:", e)

