import os

os.mkdir("/root/nueva_carpeta") #Esto por si solo daria PermissionError. Cuando ocurre el error el archivo deja de leer (si el mkdir esta a la mitad del archivo, solo lee hasta la mitad). Para que esto no ocurra creo la excepcion con try
try:
    os.mkdir("/root/nueva_carpeta") #Lo que podria generar la excepcion
except PermissionError:
    print("No tiene permisos para crear el directorio") #Lo que ocurre si se da el error
#Es parecido a un if else
# Algunas excepciones habituales son:
# FileExistsError: Se produce si el directorio ya existe.
# PermissionError: Se produce si no tenemos permisos suficientes.
# FileNotFoundError: Puede aparecer si algún directorio intermedio no existe.

#Se pueden utilizar varios bloques except para diferentes errores
ruta = input("Directorio a crear: ")
try:
    os.mkdir(ruta)
except FileExistsError:
    print("El directorio ya existe")
except PermissionError:
    print("No tiene permisos para crear el directorio")
except FileNotFoundError:
    print("Algún directorio intermedio no existe")

#Se puede guardar la informacion de la excepcion en una variable
try:
    os.mkdir("/root/nueva_carpeta")
except PermissionError as e: #El error se guarda en la variable e
    print("Error de permisos")
    print("Detalle:", e)

#Si hay que atrapar otro error en concreto se puede usar exception
try:
    os.mkdir(ruta)
except FileExistsError: #Error prestablecido que conozco
    print("El directorio ya existe")
except Exception as e: #Error generico u otro cualquiera
    print("Se ha producido otro error:", e)

#Ejemplo con input y ValueError
try:
    edad = int(input("Edad: "))
    print("Edad:", edad)
except ValueError:
    print("Debe introducir un número entero")
#El usuario esta obligado a escribir un numero entero o salta el mensaje del error

#Ejemplo de division por 0
try:
    a = int(input("Dividendo: "))
    b = int(input("Divisor: "))
    resultado = a / b
    print("Resultado:", resultado)
except ValueError:
    print("Debe introducir números enteros") #El usuario debe escribir si o si un numero
except ZeroDivisionError:
    print("No se puede dividir entre cero") #Que no puede ser 0, evidentemente

#else dentro de try
try:
    numero = int(input("Número: "))
except ValueError:
    print("Valor incorrecto")
else: #Si no ocurre el error, ocurre esto 
    print("Número correcto:", numero)

#finally despues de try
try:
    numero = int(input("Número: "))
    print("Número:", numero)
except ValueError:
    print("Valor incorrecto")
finally: #Pase lo que pase, ocurre este finally aunque el programa se quede cogido y salga con Ctrl+C
    print("Fin del intento")

#Excepciones habituales en Python
# ValueError	int("hola")
# ZeroDivisionError	10 / 0
# IndexError	acceder fuera de una lista
# KeyError	usar una clave inexistente
# FileNotFoundError	abrir un fichero inexistente
# FileExistsError	crear un directorio que ya existe
# PermissionError	acceder sin permisos

#Generar excepciones
edad = -5 #La edad es -5
if edad < 0: #Si es menor a 0...
    raise ValueError("La edad no puede ser negativa") #Sale este error (raise)

#Ejemplo
sensores_pasillo = [ #Parto de este diccionario
    {"id": 100, "estado": "up"},
    {"id": 200, "estado": "down"},
    {"id": 300, "estado": "down"},
]
def modifica_estado(sensores, id_sensor, nuevo_estado):
    if id_sensor <= 0:
        raise ValueError("El identificador debe ser positivo")
    if nuevo_estado not in ("up", "down"):
        raise ValueError("El estado debe ser 'up' o 'down'")
    for sensor in sensores:
        if sensor["id"] == id_sensor:
            sensor["estado"] = nuevo_estado
            return
    raise ValueError(f"No existe ningún sensor con id {id_sensor}") # Solo llegamos aquí si no encontramos el sensor.