# Cree un programa que pida por teclado el ingreso de un usuario y contraseña,
# luego de ello utilice las funciones validaUsuario y validaClave, ambas en un
# módulo llamado seguridad. Dichas funciones deben realizar lo siguiente:
# validaUsuario:
#  El nombre de usuario debe contener un mínimo de 6 caracteres y un
# máximo de 12.
#  El nombre de usuario debe ser alfanumérico. Si no lo cumple indicar el
# mensaje: “El nombre de usuario puede contener solo letras y números”
#  Nombre de usuario válido, retorna True
# validaClave:
#  La contraseña debe contener un mínimo de 8 caracteres
#  Una contraseña debe contener letras minúsculas, mayúsculas, números y
# al menos 1 carácter no alfanumérico
#  La contraseña no puede contener espacios en blanco
#  Contraseña válida, retorna True
#  Contraseña no válida, retorna el mensaje: “La contraseña elegida no es
# segura”

import seguridad as seguro


user = input("Ingresa tu usuario (debe contener un minimo 6 caracteres y un maximo de 12, debe tener combinacion con numeros): \n")
clave = input("Ingrese una contraseña (debe tener un minimo de 8 caracteres, al menos una mayuscula, una minuscula, un numero y un simbolo): \n")

user_correcto = seguro.valida_usuario(user)
clave_correcta = seguro.valida_clave(clave)


print(user_correcto)
print(clave_correcta)

if user_correcto == True and clave_correcta == True:
    dic_user= {
        "Nombre Usuario: " : user,
        "Contraseña: " : clave
    }

    print("Tu nombre de usuario y contraseña son: \n ", dic_user)