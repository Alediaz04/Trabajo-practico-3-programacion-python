# Escribir una función que reciba una frase y devuelva un diccionario con las
# palabras que contiene y su longitud

def funcion_frase(frase):
    palabras = frase.split()        
    diccionario = {}               

    for palabra in palabras:        
        diccionario[palabra] = len(palabra)   

    return diccionario

frase_user = input("Ingresa una frase a analizar: ")

resultado = funcion_frase(frase_user)    

print(resultado)