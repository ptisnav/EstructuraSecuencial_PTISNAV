try:
    num1=int(input("Ingrese un número: "))
    num2=int(input("Ingrese otro número: "))
    distancia=abs(num1-num2)
    print("La distancia entre ambos valores es: ",distancia)
except ValueError:
    print("Ingrese un numero válido")