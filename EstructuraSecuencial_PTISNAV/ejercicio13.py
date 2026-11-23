import math
try:
    numero=float(input("Ingrese un número: "))
    if numero>=0:
        rcuadrado=math.sqrt(numero)
        rcubo=numero**(1/3)
        print("La raiz cuadrada es: ",round(rcuadrado,2))
        print("La raiz cúbica es: ",round(rcubo,2))
    else:
        raise ValueError
except ValueError:
    print("Introduce un valor válido (debe ser un número mayor que 0)")
