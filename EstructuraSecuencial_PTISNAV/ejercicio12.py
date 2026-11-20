import math
try:
    x1=int(input("Ingrese el primer valor del primer par: "))
    x2=int(input("Ingrese el segundo valor del primer par: "))
    y1=int(input("Ingrese el primer valor del segundo par: "))
    y2=int(input("Ingrese el segundo valor del segundo par: "))
    par1= [x1,y1]
    par2= [x2,y2]
    distancia=math.dist(par1,par2)
    print("La distancia entre los pares de puntos es ",round(distancia,2))
except ValueError:
    print("Ingrese unos valores válidos")