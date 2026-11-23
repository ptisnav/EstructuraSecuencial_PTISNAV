#Ejercicio 16: Dos vehículos viajan a diferentes velocidades (v1 y v2) y están distanciados por una distancia d. El que está detrás viaja a una velocidad mayor. Se pide hacer un algoritmo para ingresar la distancia entre los dos vehículos (km) y sus respectivas velocidades (km/h) y con esto determinar y mostrar en que tiempo (minutos) alcanzará el vehículo más rápido al otro.
try:
    v1=float(input("Ingrese la velocidad del primer vehículo (en km/h)"))
    v2=float(input("Ingrese la velocidad del segundo vehículo (en km/h)"))
    dist=float(input("Ingrese la distancia entre ambos vehículos (en km)"))
    if v1>v2 and v1>0 and v2>0:
        tiempo=(d/(v1-v2))*60
        print("El tiempo que tardará el vehículo 1 en alcanzar al vehículo 2 es de",tiempo, "minutos.")
    else:
        raise ValueError
except ValueError:
    print("La velocidad del primer vehículo debe ser mayor que la del segundo y ambas mayores que cero.")