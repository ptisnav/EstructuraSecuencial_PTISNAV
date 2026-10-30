#Escribir un programa que pregunte al usuario su nombre, y luego lo salude.
try:
    nombre=input(str("Ingrese el nombre: "))
    if nombre.isalpha():
        print("Hola ", nombre)
    else:
        raise ValueError
except ValueError:
    print("Ingrese una cadena válida")
