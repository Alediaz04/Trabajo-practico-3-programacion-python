# Realice el ejercicio 5 del practico número 2 (listas de tuplas), pero
# implementando la/s función/es necesaria/s

#Codigo con FUNCIONES

def agregar_alumno(lista):
    nombre = input("Ingresa el nombre del alumno: ")
    dni = int(input("Ingresa el DNI del alumno: "))
    materia = input("Ingresa la materia del alumno: ")
    lista.append((nombre, dni, materia))
    print("Alumno agregado correctamente.")
    return lista

def buscar_por_dni(lista):
    dni_buscar = int(input("Ingrese el DNI del alumno: "))
    encontrado = False
    for alumno in lista:
        if alumno[1] == dni_buscar:
            print(f"ALUMNO ENCONTRADO: {alumno[0]}, Materia: {alumno[2]}")
            encontrado = True
            break
    if not encontrado:
        print("No se encontró ningún alumno con ese DNI.")

def contar_por_materia(lista):
    materia_buscar = input("Ingrese la materia: ")
    contador = 0
    for alumno in lista:
        if alumno[2].lower() == materia_buscar.lower():
            contador += 1
    print(f"Cantidad de alumnos que cursan {materia_buscar}: {contador}")

def menu():
    datos_alumno = []
    opcion = 0
    while opcion != 4:
        print("\n--- MENÚ ---")
        print("1- Agregar Alumnos")
        print("2- Buscar alumno por DNI y ver materia que cursa")
        print("3- Ingresar materia y mostrar cantidad de alumnos en esta")
        print("4- SALIR")

        try:
            opcion = int(input("Ingrese una opción: "))
        except ValueError:
            print("Debes ingresar un número válido.")
            continue

        match opcion:
            case 1:
                datos_alumno = agregar_alumno(datos_alumno)
            case 2:
                buscar_por_dni(datos_alumno)
            case 3:
                contar_por_materia(datos_alumno)
            case 4:
                print("Saliendo del programa.")
            case _:
                print("Opción inválida, intente nuevamente.")

menu()




#CODIGO BASE
"""Escribir un programa que permita cargar y procesar datos de alumnos del ITU en
una lista de tuplas con la siguiente forma: (nombre, dni, materia). Ejemplo:
[(“Manuel Juarez”, 19823451, “Matematica”), (“Silvana Paredes”, 22709128,
“Programacion”), (“Rosa Ortiz”, 15123978, “Redes”), (“Luciana Hernandez”,
38981374, “Programacion”)]. Hacer un menú iterativo que permita al usuario
realizar las siguientes operaciones:
 Agregar alumnos a la lista.
 Dado el DNI de un alumno, ver las materias que cursa.
 Dada una materia, mostrar la cantidad de alumnos que la cursan."""

# datos_alumno = []

# #Menu iterativo

# opcion = 1
# while opcion != 4:
#     print("1- Agregar Alumnos")
#     print("2- Buscar alumno por DNI y ver materia que cursa")
#     print("3- Ingresar materia y mostrar cantidad de alumnos en esta")
#     print("4- SALIR")

#     opcion = int(input("Ingrese una opcion: "))
#     match opcion:
#         case 1:
#             print("Agregando Alumno")
#             nombre_alumno = input("Ingresa el nombre del alumno: ")

#             dni_alumno = int(input("Ingresa el DNI del alumno: "))

#             materia_alumno = input("Ingresa la materia del alumno: ")

#             datos_alumno.append([nombre_alumno, dni_alumno, materia_alumno])
            
#             print("Alumnos actuales: ", datos_alumno)

#         case 2:
#             print("Buscar alumno por dni")
#             dni_buscar = int(input("Ingrese el DNI del alumno: "))
#             esta = False
#             for alumno in datos_alumno:
#                 if alumno[1] == dni_buscar:
#                     print(f"ALUMNO ENCONTRADO: {alumno[0]}, Materia: {alumno[2]} ")
#                     encontrado = True
#                     break
#                 if not encontrado:
#                     print("No se encontro ningun alumno con este dni :( ")


#         case 3: 
#             print("Buscar Materia y cantidad de alumnos que la cursan") 
#             materia_buscar = input("Ingrese la materia: ")
#             contador = 0
#             for alumno in datos_alumno:
#                 if alumno[2].lower() == materia_buscar.lower():
#                     contador += 1
#             print(f"Cantidad de alumnos que cursan {materia_buscar}: {contador}")
#         case 4: 
#             print("Saliendo del programa.")


#         case _:
#             print("Opción invalida, ingresa otra opcion")
