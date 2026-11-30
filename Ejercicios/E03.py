# Ejercicio 1. Contar del 0 al 9
# Utiliza un bucle for y range() para mostrar los números del 0 al 9.
for x in range(0, 9 +1):
    print(x)

# Ejercicio 2. Contar del 1 al 10
# Modifica el ejercicio anterior para mostrar:
# 1
# 2
# 3
# ...
# 10
for x in range(1, 10 +1):
    print(x)

# Ejercicio 3. Sumar del 1 a un número
# Pide al usuario un número entero positivo.
# Utiliza un acumulador para calcular la suma desde 1 hasta ese número.
# Por ejemplo, si introduce 5:
# 1 + 2 + 3 + 4 + 5 = 15

# Ejercicio 4. Repetir hasta introducir cero
# Pide números al usuario continuamente.
# Cada vez que introduzca un número distinto de 0, muéstralo.
# Cuando escriba 0, termina el programa.
# Resuélvelo utilizando while sin utilizar break.
numero = int(input("Introduce un número (0 para terminar): "))
while numero != 0:
    print("Has introducido:", numero)
    numero = int(input("Introduce otro número (0 para terminar): "))

# Ejercicio 5. El mismo problema con break
# Repite el ejercicio anterior, pero esta vez utiliza:
# while True:
# y una instrucción break.
while True:
    numero = int(input("Introduce un número (0 para terminar): "))
    if numero == 0:
        break
    print("Has introducido:", numero)
print("Fin del programa")

# Ejercicio 6. Recorrer una palabra
# Pide al usuario una palabra y muestra cada carácter en una línea distinta.
# Por ejemplo:
# Palabra: casa
# c
# a
# s
# a
nombre = casa
for x in nombre:
    print(x)

# Ejercicio 7. Mostrar posiciones y caracteres
# Pide una palabra al usuario y muestra la posición y el carácter correspondiente.
# Por ejemplo:
# Palabra: sol
# 0: s
# 1: o
# 2: l
nombre2 = sol
for i in range(len(nombre2)):
    print(f"{i}: {nombre2[i]}")