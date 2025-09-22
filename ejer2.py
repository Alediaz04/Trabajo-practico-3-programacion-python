# Escriba una función en Python que indique si un número es perfecto. Utilice una
# función auxiliar que calcule los divisores propios.
# Nota: Un número perfecto es un número entero positivo que es igual a la suma
# de sus divisores positivos.
# Ej.:
# Entrada: 6 (1+2+3)
# Salida: True

def divisores_propios(n):
    """Devuelve una lista con los divisores propios de n (excluyendo a n)."""
    return [i for i in range(1, n) if n % i == 0]

def es_perfecto(n):
    """Indica si n es un número perfecto."""
    return sum(divisores_propios(n)) == n


numero = int(input("Ingrese un número entero positivo: "))

if es_perfecto(numero):
    print(f"{numero} es un número perfecto")
else:
    print(f"{numero} NO es un número perfecto ")
