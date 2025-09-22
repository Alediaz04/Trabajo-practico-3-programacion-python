#  El módulo se denominará operaciones.py y contendrá 4 funciones para realizar
# una suma, una resta, un producto y una division entre dos números. Todas
# ellas devolverán el resultado.
#  En las funciones del módulo deberá de haber tratamiento e invocación manual
# de errores para evitar que se quede bloqueada una funcionalidad, eso incluye:
#  ValueError: En caso de que se envíen valores a las funciones que no sean
# números. Además deberá aparecer un mensaje que informe Error: Tipo
# de dato no válido.
#  ZeroDivisionError: En caso de realizar una división por cero. Además
# deberá aparecer un mensaje que informe Error: No es posible dividir
# entre cero.

def suma():
    try:
        a = float(input("Ingresa el primer numero: "))
        b = float(input("ingresa el segundo numero: "))
    except ValueError:
        print("Error: debes ingresar un numero valido")
        return 

    suma = a + b
    print(f"La suma de {a} + {b} es: {suma}")


    


def resta():
    try:
        a = float(input("Ingresa el primer numero: "))
        b = float(input("ingresa el segundo numero: "))
    except ValueError:
        print("Error: debes ingresar un numero valido")
        return 
    resta = a - b
    print(f"El resultado de la resta de {a} - {b} es: {resta}")

def producto():
    try:
        a = float(input("Ingresa el primer numero: "))
        b = float(input("ingresa el segundo numero: "))
    except ValueError:
        print("Error: debes ingresar un numero valido")
        return 
    multi = a * b
    print(f"El resultado de la multiplicacion de {a} X {b} es: {multi}")

def division():
    try:
        a = float(input("Ingresa el primer numero: "))
        b = float(input("ingresa el segundo numero: "))
        division = a / b
    except ValueError:
        print("Error: debes ingresar un numero valido")
        return 
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
        return
    
    print(f"El resultado de la division es {a} / {b} es: {division}")




