try:
    parcial1=float(input("Introduzca la calificación del primer examen parcial: "))
    parcial2 = float(input("Introduzca la calificación del segundo examen parcial: "))
    parcial3 = float(input("Introduzca la calificación del tercer examen parcial: "))
    exfinal=float(input("Introduzca la calificación del examen final: "))
    trabajo=float(input("Introduzca la calificación del trabajo: "))
    if 0 < (parcial1 and parcial2 and parcial3 and exfinal and trabajo) < 10:
        mediaparcial=(parcial1+parcial2+parcial3)/3
        nota=mediaparcial*0.55+exfinal*0.3+trabajo*0.15
        print("El nota es: ",round(nota,3))
    else:
        raise ValueError
except ValueError:
    print("Ingrese un valores válidos")


