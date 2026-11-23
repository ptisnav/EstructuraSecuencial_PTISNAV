#Ejercicio 14: Dado un número de dos cifras, diseñe un algoritmo que permita obtener el número invertido. Ejemplo, si se introduce 23 que muestre 32.
try:
    numero=int(input("Ingrese un número de dos cifras: "))
    if numero>100:
        raise ValueError
    else:
        cifra1=numero//10
        cifra2=numero%10
        numinvert=cifra2*10+cifra1
        print("El número con sus cifras invertidas es",numinvert)
except ValueError:
    print ("Introduzca un número de dos cifras")