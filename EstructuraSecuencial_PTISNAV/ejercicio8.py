try:
    sueldobase=float(input("Ingrese el sueldo base: "))
    venta1=float(input("Importe de la venta 1: "))
    venta2=float(input("Importe de la venta 2: "))
    venta3=float(input("Importe de la venta 3: "))
    if sueldobase or venta1 or venta2 or venta3 <0:
        raise ValueError
    else:
        ventastotal=(venta1+venta2+venta3)*10/100
        sueldofinmes=(sueldobase+ventastotal)
        print("El beneficio por las comisiones de las ventas es ",round(ventastotal,2), "€")
        print("El sueldo percibido a final de mes asciende a ", round(sueldofinmes,2), "€")
except ValueError:
    print("Los valores introducidos no son válidos")