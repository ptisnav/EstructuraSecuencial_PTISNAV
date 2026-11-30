#Ejercicio 19: Escribir un algoritmo para calcular la nota final de un estudiante, considerando que: por cada respuesta correcta 5 puntos, por una incorrecta -1 y por respuestas en blanco 0. Imprime el resultado obtenido por el estudiante.
try:
    correcto=int(input("Introduzca la cantidad de respuestas correctas: "))
    incorrecto=int(input("Introduzca la cantidad de respuestas incorrectos: "))
    nulas=int(input("Introduzca la cantidad de respuestas en blanco: "))
    notafinal=correcto*5+incorrecto*-1+nulas*0
    print("La nota final es: ", notafinal)
except ValueError:
    print("Ingrese valores válidos")