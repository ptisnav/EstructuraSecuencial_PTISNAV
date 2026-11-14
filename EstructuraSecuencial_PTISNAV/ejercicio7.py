try:
    minutos=float(input("Introduzca el número de minutos que quiera convertir a horas: "))
    if minutos<0:
        raise ValueError
    else:
        horas=minutos/60
        print(minutos, " minutos son ",round(horas,2)," horas")
except ValueError:
    print("El valor introducido no es valido")