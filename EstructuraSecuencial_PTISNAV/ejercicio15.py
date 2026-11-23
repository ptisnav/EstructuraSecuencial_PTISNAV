#Ejercicio 15: Dadas dos variables numéricas A y B, que el usuario debe teclear, se pide realizar un algoritmo que intercambie los valores de ambas variables y muestre cuánto valen al final las dos variables.
try:
    A=int(input("Ingrese el numero de la variable A: "))
    B=int(input("Ingrese el numero de la variable B: "))
    apoyo=A
    A=B
    B=apoyo
    print("La variable A ahora vale", A ,"y la variable B ahora vale", B)
except ValueError:
    print("Ingrese un número válido")