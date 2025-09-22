# Escriba una función en Python que reciba una lista de valores enteros y devuelva
# otra lista sólo con aquellos valores pares.
# Ej.:
# Entrada: [1, 2, 3, 4, 5, 6, 7, 8, 9]
# Salida: [2, 4, 6, 8]
##Primer resolucion del codigo sin uso de funcion (Lo primero que se me ocurrio)
# num = 1

# lista = []
# while num != 0:
#     num = int(input("Ingresa tu Numero: "))
#     par = num % 2

#     if par == 0:
#         print("El numero es par")
#         lista.append(num)
#         print(lista)

#     else:
#         print("El numero no es par")

# print(f"Los numeros guardados en la lista son: {lista}")


##Segunda solucion (con funcion)
def funcion_valor(lista):
    
    return [num for num in lista if num % 2 == 0]


num = input("Ingresa números enteros separados por comas: ")


valores = [int(x.strip()) for x in num.split(",")]


pares = funcion_valor(valores)


print(f"Números pares: {pares}")
