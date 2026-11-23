#Ejercicio 17: Un ciclista parte de una ciudad A a las HH horas, MM minutos y SS segundos. El tiempo de viaje hasta llegar a otra ciudad B es de T segundos. Escribir un algoritmo que determine la hora de llegada a la ciudad B.
try:
    HH=int(input("Ingrese la hora de salida (solo la hora): "))
    MM=int(input("Ingrese los minutos de salida: "))
    SS=int(input("Ingrese los segundos de salida: "))
    T =int(input("Ingrese el tiempo de viaje en segundos: "))
    if HH and SS and MM and T >0:
        salida=HH*3600+MM*60+SS
        llegada= T+salida
        horallegada= llegada//3600
        minllegada= llegada%3600
        segllegada= llegada%60
        print("La hora de llegada es a las ", horallegada,"horas, ", minllegada,"minutos y", segllegada, "segundos.")
    else:
        raise ValueError
except ValueError:
    print("Ingrese un valores valido")