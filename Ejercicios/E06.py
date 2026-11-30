# Ejercicio 1. Directorio actual
# Utiliza el módulo os para mostrar el directorio actual.
import os
dir_act = os.getcwd()
print("Directorio actual: ", dir_act)

# Ejercicio 2. Contenido de /tmp
# Obtén el contenido de /tmp con os.listdir() y listas el contenido con un bucle for.
dir_tmp = os.listdir("/tmp")
for x in dir_tmp:
    print(x)

# Ejercicio 3. Crear directorio
# Pide al usuario un nombre y crea dentro de /tmp un directorio con ese nombre.
nombre_dir = input("Escribe el nombre de un directorio: ")
ruta = "/tmp/" + nombre_dir
try:
    os.mkdir(ruta)
    print("Archivo creado en", ruta)
except FileExistsError:
    print("El archivo ya existe")
except PermissionError:
    print("No tienes permisos para crear cosas aqui")

# Ejercicio 4. Renombrar un archivo
# Suponga que existe /tmp/informe.txt. Utiliza os.rename() para renombrarlo como /tmp/informe.old.
try:
    os.rename("/tmp/informe.txt", "/tmp/informe.old")
    print("El archivo /tmp/infome.txt se ha renombrado a informe.old")
except FileNotFoundError:
    print("El archivo no existe")