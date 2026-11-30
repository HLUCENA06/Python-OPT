import os # Esto es el modulo, es como una caja de herramientas
directorio_actual = os.getcwd() #Variable que almacena una herramienta (funcion) del modulo os para indicar el directorio actual
print("El script se ejecuta desde: ", directorio_actual)

#La funcion de arriba no requeria de ningun parametro concreto, pero hay otras funciones que pueden necesitarla
carpeta_backup = "/var/backup/diarios"
os.mkdir(carpeta_backup) #Crea un directorio en la ruta establecida en el parametro (que este caso el parametro es una variable)
print("Directorio creado en: ", carpeta_backup)
#Si la carpeta ya existe o no se tienen permisos, python detendra el script. Para evitar esto se puede usar execpciones o (en el caso de mkdir) usar os.makedir

#Hay otras funciones que pueden tener parametros opcionales
files_dir_actual = os.listdir() #Es como un ls. Directorio actual
files_dir_backup = os.listdir(carpeta_backup) #ls al directorio de los backups establecido arriba
print(files_dir_actual)
print(files_dir_backup)

#Tambien hay funciones con mas de un parametro, siendo en ciertos casos obligatorio
log_actual = "/var/log/servidor.log"
log_rotado = "/var/log/servidor.log.old"
os.rename(log_actual, log_rotado) #Esta funcion renombra o mueve archivos o carpetas. Primero va la ruta del archivo original y despues el destino
#No siempre hay que usar variables si o si
os.rename(log_actual, "/home/yo/copialog") #El archivo se mueve a ese destino
#Las funciones con varios parametros tienen un orden predeterminado, en el caso de os.rename es primero el origen (src) y despues el destino (dst). Pero no necesariamente tiene que ser asi si se establece de cierta forma
os.rename(dst=log_actual, src=log_rotado) #En este caso va primero el destino y luego el origen