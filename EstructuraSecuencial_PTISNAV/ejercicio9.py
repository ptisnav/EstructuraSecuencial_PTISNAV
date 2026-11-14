try:
    compra=float(input("Ingrese el valor de la compra: "))
    pago=compra-(compra*0.15)
    print("El valor final de la compra son: ",compra, "€")
except ValueError:
    print("El valor de la compra no es válido")
