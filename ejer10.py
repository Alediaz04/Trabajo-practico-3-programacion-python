# Como ejercicio, escriba una función que use la funcion tomaNumero para leer un
# número del teclado y que maneje la excepción ErrorNumeroMalo
def tomaNumero():
    try:
        numero = input("ingrese un numero: ")

        if not numero.isnumeric():
            raise ValueError("El valor ingresado es incorrecto")
        
        return numero
    except ValueError as mensaje:
        print(mensaje)
        return False
    
respuesta = tomaNumero()
if respuesta is not False:
    print(f"El numero ingresado es: {respuesta} ")

