#Ejercicio 18: Pedir el nombre y los dos apellidos de una persona y mostrar las iniciales
try:
    nombre=input("Ingrese su nombre:")
    apellido1=input("Ingrese su primer apellido: ")
    apellido2=input("Ingrese su segundo apellido: ")
    if nombre.isalpha() and apellido1.isalpha() and apellido2.isalpha():
        inicialnombre=nombre[0]
        inicialapellido1=apellido1[0]
        inicialapellido2=apellido2[0]
        print("Sus iniciales son: ", inicialnombre, inicialapellido1, inicialapellido2)
    else:
        raise ValueError
except ValueError:
    print("Introduzca datos válidosn (solo letras)")
