import math
try:
    cateto1=float(input("Ingrese el valor del primer cateto: "))
    cateto2=float(input("Ingrese el valor del segundo cateto: "))
    hipotenusa=math.sqrt(math.pow(cateto1,2)+math.pow(cateto2,2))
    print("Si aplicamos el teorema de Pitágoras, el valor de la hipotenusa es: ",round(hipotenusa,2))
except ValueError:
    print("Ingrese unos valores válidos")