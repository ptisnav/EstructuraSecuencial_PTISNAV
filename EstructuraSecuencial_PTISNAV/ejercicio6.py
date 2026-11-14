try:
    num1=float(input("Introduzca el primer número: "))
    num2=float(input("Introduzca el segundo número: "))
    num3=float(input("Introduzca el tercer número: "))
    media=(num1+num2+num3)/3
    print("La media es: ",round(media,2))
except ValueError:
    print("Los valores introducidos no son válidos")