# Los empleados de una fábrica trabajan en dos turnos, Diurno y Nocturno. Se
# desea calcular el jornal diario de acuerdo a las siguientes reglas:
#  La tarifa de las horas diurnas es de $350
#  La tarifa de las horas nocturnas es de $400
#  En caso de ser festivo, la tarifa se incrementa en un 10% en caso de turno
# diurno y en un 15% para el nocturno.
# Desarrolle una función que permita ingresar por teclado la siguiente información
# para, al menos, 2 empleados, nombre del trabajador, el número de horas
# trabajadas, el turno y el tipo de día (“Festivo”, “Laborable”), para ello se podría
# utilizar 1 “diccionario” para registrar la información y si los datos ingresados
# son correctos llamar a otra función que realice el cálculo del sueldo a cobrar en
# ese día. Mostrar por pantalla los datos ingresados y el sueldo calculado para cada
# empleado

def calcular_sueldo(empleado):
    horas = empleado["horas"]
    turno = empleado["turno"]
    dia = empleado["dia"]

    if turno == "diurno":
        tarifa = 350
    elif turno == "nocturno":
        tarifa = 400
    else:
        return "Error: turno inválido"

    if dia == "festivo" and turno == "diurno":
        tarifa *= 1.10
    elif dia == "festivo" and turno == "nocturno":
        tarifa *= 1.15

    sueldo = horas * tarifa
    return sueldo

print("Datos del primer empleado")
nombre_empleado_1 = input("Nombre: ")
horas_1 = int(input("Horas trabajadas: "))
turno_1 = input("Turno (diurno/nocturno): ").lower()
dia_1 = input("Día (festivo/laborable): ").lower()

print("Datos del segundo empleado")
nombre_empleado_2 = input("Nombre: ")
horas_2 = int(input("Horas trabajadas: "))
turno_2 = input("Turno (diurno/nocturno): ").lower()
dia_2 = input("Día (festivo/laborable): ").lower()

empleado_1 = {"nombre": nombre_empleado_1, "horas": horas_1, "turno": turno_1, "dia": dia_1}
empleado_2 = {"nombre": nombre_empleado_2, "horas": horas_2, "turno": turno_2, "dia": dia_2}

diccionario = {"primer empleado": empleado_1, "segundo empleado": empleado_2}

for clave, datos in diccionario.items():
    sueldo = calcular_sueldo(datos)
    print(f"{clave}: {datos['nombre']} trabajó {datos['horas']} horas en turno {datos['turno']} ({datos['dia']}) y cobrará ${sueldo}")

