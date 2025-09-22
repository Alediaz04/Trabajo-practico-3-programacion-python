

def valida_usuario(user):
    #Min: 6 caracters Max 12
    
    longitud = len(user)
    if longitud >= 6 and longitud <= 12:
        
        if user.isalnum():
              print("El usuario se guardo correctamente")
              return True
        else:      
            print("El usuario no es Alfanumerico")
    else:
        print("El usuario ingresado NO esta dentro de la longitud permitida")        

    

def valida_clave(clave):
    if len(clave) < 8:
        print("No cumple la longitud minima")
        return False  

    tiene_mayus = False
    tiene_minus = False
    tiene_num = False
    tiene_simbolo = False

    for c in clave:
        if c.isupper():
            tiene_mayus = True
        elif c.islower():
            tiene_minus = True
        elif c.isdigit():
            tiene_num = True
        elif not c.isalnum():
            tiene_simbolo = True

    if all([tiene_mayus, tiene_minus, tiene_num, tiene_simbolo]):
        print("La contraseña es segura")
        return True
    else:
        print("La contraseña elegida no es segura")
        return False
    