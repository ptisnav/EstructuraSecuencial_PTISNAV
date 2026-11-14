try:
    grfarenheit=float(input("Ingrese el valor de la temperatura en grados Farenheit: "))
    grcelsius= (grfarenheit-32)*5/9
    print("La temperatura en grados celsius es: ",round(grcelsius,2)," ºC")
except ValueError:
    print("La temperatura introducida no es válida")