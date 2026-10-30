#Calcular el perímetro y área de un rectángulo dada su base y su altura
try:
    base=float(input("Ingrese el valor de la base: "))
    altura=float(input("Ingrese el valor de la altura: "))
    if base>0 and altura>0:
        area=base*altura
        perimetro=2*base+2*altura
        print("El valor del área es ",area," y el del perímetro es ", perimetro)
except ValueError:
    print("Los datos introducidos no son válidos")