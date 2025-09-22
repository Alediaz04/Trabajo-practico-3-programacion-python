# Escriba una función en Python que indique si un número está en un determinado
# rango de numeros.
# Ej.:
# Entrada: valor=3; lim_inferior=2; lim_superior=5
# Salida: True

def function_rango(i, men, may):

    if i >= men and i <= may:
        print("El numero ingresado esta en el rango" )
    else:
        print("El numero no esta en el rango")    




inferior = 2
superior = 5
ingresado = int(input("Ingresa un valor: "))


function_rango(ingresado, inferior, superior)

print(function_rango)
