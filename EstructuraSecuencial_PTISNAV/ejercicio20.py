#Ejercicio 20 Diseñar un algoritmo que nos diga el dinero que tenemos (en euros y céntimos) después de pedirnos cuantas monedas tenemos (de 2€, 1€, 50 céntimos, 20 céntimos o 10 céntimos).
try:
    doseuros=int(input("Ingrese la cantidad de monedas de dos euros que tiene: "))
    uneuro=int(input("Ingrese la cantidad de monedas de un euro que tiene: "))
    cincuentacent=int(input("Ingrese la cantidad de monedas de cincuenta céntimos que tiene: "))
    veintecent=int(input("Ingrese la cantidad de monedas de veinte céntimos que tiene: "))
    diezcent=int(input("Ingrese la cantidad de monedas de diez céntimos que tiene: "))
    total=doseuros*200+uneuro*100+cincuentacent*50+veintecent*20+diezcent*10
    euros=total//100
    centimos=total%100
    print("El valor final es: ", euros, "€ y ", centimos, "céntimos.")
except ValueError:
    print("Ingrese valores válidos")