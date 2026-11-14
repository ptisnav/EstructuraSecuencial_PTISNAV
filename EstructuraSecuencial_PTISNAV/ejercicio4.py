try:
    num1=float(input("Ingrese el valor del primer número: "))
    num2=float(input("Ingrese el valor del segundo número: "))
    suma=num1+num2
    resta=num1-num2
    multiplicacion=num1*num2
    division=num1/num2
    print("La suma es: ",round(suma,2))
    print("La resta es: ",round(resta,2))
    print("La multiplicación es: ",round(multiplicacion,2))
    print("La división es: ",round(division,2))
except ValueError:
    print("Introduce números válidos")
