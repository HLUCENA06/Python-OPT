
SERVIDORES = [
    {
        "id": 101, "nombre": "web-01", "ip": "192.0.2.10", "rol": "web",
        "estado": "encendido", "cpu": 42, "ram": 55,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    },
    {
        "id": 102, "nombre": "web-02", "ip": "192.0.2.11", "rol": "web",
        "estado": "encendido", "cpu": 91, "ram": 82,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    },
    {
        "id": 103, "nombre": "db-01", "ip": "192.0.2.20", "rol": "bd",
        "estado": "encendido", "cpu": 76, "ram": 94,
        "servicios": {"ssh": "activo", "mariadb": "activo"},
    },
    {
        "id": 104, "nombre": "db-02", "ip": "192.0.2.21", "rol": "bd",
        "estado": "apagado", "cpu": 22, "ram": 63,
        "servicios": {"ssh": "activo", "mariadb": "inactivo"},
    },
    {
        "id": 105, "nombre": "dns-01", "ip": "192.0.2.30", "rol": "dns",
        "estado": "encendido", "cpu": 18, "ram": 27,
        "servicios": {"ssh": "activo", "bind9": "activo"},
    },
    {
        "id": 106, "nombre": "backup-01", "ip": "192.0.2.40", "rol": "copias",
        "estado": "encendido", "cpu": 88, "ram": 92,
        "servicios": {"ssh": "activo", "rsync": "inactivo"},
    },
    {
        "id": 107, "nombre": "proxy-01", "ip": "192.0.2.50", "rol": "proxy",
        "estado": "apagado", "cpu": 39, "ram": 44,
        "servicios": {"ssh": "activo", "squid": "activo"},
    },
    {
        "id": 108, "nombre": "monitor-01", "ip": "192.0.2.60", "rol": "monitorizacion",
        "estado": "encendido", "cpu": 67, "ram": 72,
        "servicios": {"ssh": "inactivo", "prometheus": "activo"},
    },
]

LISTAUNO = [
    {
        "id": 101, "nombre": "web-01", "ip": "192.0.2.10", "rol": "web",
        "estado": "encendido", "cpu": 42, "ram": 55,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    }
]

# Apartado 1. Mostrar inventario
# Objetivo: recorrer una lista de diccionarios y mostrar resultados formateados.
# Implementa la función sugerida:
# def mostrar_inventario(servidores):
#     """Muestra la información básica de los servidores recibidos."""
# Requisitos:
# Muestra, al menos, el ID, el nombre, el rol, el estado, el porcentaje de CPU y el de RAM.
# Recorre la lista recibida por parámetro: no accedas directamente a SERVIDORES dentro de esta función.
# Si la lista está vacía, muestra un mensaje explicativo en lugar de una tabla vacía.
# Utiliza f-strings para mejorar la presentación.
# La función también debe funcionar con una lista que contenga un solo equipo.
def mostrar_inventario(servidores):
    if not servidores: #¿Esta la lista vacia?
        print("No hay servidores registrados") #Si, esta vacia
        return
    #Si no esta vacia
    print(f"{'ID':<6} {'NOMBRE':<15} {'ROL':<16} {'ESTADO':<12} {'CPU':>5} {'RAM':>6}") #Cuando encuentra una lista (servidores=LISTAUNO; por ejemplo) hace este print, si no existe, el de arriba
    print("-" * 65)
    
    for servidor in servidores:
        cpu_str = f"{servidor['cpu']}%" #Escribo estas variables por separado para que los % no salgan separados
        ram_str = f"{servidor['ram']}%"

        print(
            f"{servidor['id']:<6} "
            f"{servidor['nombre']:<15} "
            f"{servidor['rol']:<16} "
            f"{servidor['estado']:<12} "
            f"{cpu_str:>5} "
            f"{ram_str:>6}"
            )

print("=== INVENTARIO COMPLETO ===")
mostrar_inventario(SERVIDORES) #Busca una lista servidor llamado SERVIDORES

print("\n=== UN SOLO SERVIDOR (Requisito 5) ===")
mostrar_inventario(LISTAUNO) #Busca una lista llamada LISTAUNO

print("\n=== LISTA VACÍA (Requisito 3) ===")
mostrar_inventario([])

# Apartado 2. Búsqueda
# Objetivo: usar bucles, condicionales, funciones y listas nuevas.
# Implementa estas funciones:
# def buscar_por_id(servidores, identificador):
#     """Devuelve el diccionario correspondiente o None si no existe."""
# Requisitos:
# Buscar por ID debe devolver el servidor encontrado y None si no existe.
# Presenta las coincidencias reutilizando mostrar_inventario().
def buscar_por_id(servidores, identificador):
    for servidor in servidores: 
        if servidor['id'] == identificador: #compara el id del servidor con el identificador escrito
            return servidor
    return None

print("\n=== BÚSQUEDA POR ID (Existente: 103) ===")
encontrado = buscar_por_id(SERVIDORES, 103)
if encontrado is not None:
    mostrar_inventario([encontrado])
else:
    print("No se ha encontrado ningún servidor con ese ID.")

print("\n=== BÚSQUEDA POR ID (Inexistente: 999) ===")
no_encontrado = buscar_por_id(SERVIDORES, 999)
if no_encontrado is not None:
    mostrar_inventario([no_encontrado])
else:
    print("No se ha encontrado ningún servidor con ese ID.")

# Apartado 3. Filtrado
# Implementa esta función:
# def filtrar_por_estado(servidores, estado):
#     """Devuelve una lista con los servidores del estado indicado."""
# def filtrar_por_rol(servidores, rol):
#     """Devuelve una lista con los servidores del rol indicado."""
# Requisitos:
# El filtro debe devolver una lista nueva y no deben borra datos del inventario original.
# Si no hay coincidencias, la lista resultante será [].
# Presenta las coincidencias reutilizando mostrar_inventario().
def filtrar_por_estado(servidores, estado):
    resultado = [] #Creo una lista nueva para no tocar la original
    for servidor in servidores:
        if servidor['estado'] == estado: #Comprueba que el estado que he seleccionado (naranja) coincide con el de la lista real(azul)
            resultado.append(servidor) #los servidores con el estado que he seleccionado apareceran en la nueva lista (resultado) con esta regla
    return resultado #Y salen filtrados con este return

def filtrar_por_rol(servidores, rol):
    resultado = []
    for servidor in servidores:
        if servidor['rol'] == rol:
            resultado.append(servidor)
    return resultado

print("\n=== FILTRADO POR ESTADO (apagado) ===")
apagados = filtrar_por_estado(SERVIDORES, "apagado")
mostrar_inventario(apagados)

print("\n=== FILTRADO POR ROL (web) ===")
webs = filtrar_por_rol(SERVIDORES, "web")
mostrar_inventario(webs)

print("\n=== FILTRADO SIN COINCIDENCIAS (rol: correo) ===")
sin_resultados = filtrar_por_rol(SERVIDORES, "correo")
mostrar_inventario(sin_resultados)

# Apartado 4. Estadísticas
# Implementa:
# def calcular_resumen(servidores):
#     """Devuelve un diccionario con las estadísticas globales."""
# def mostrar_resumen(servidores):
#     """Presenta las estadísticas de forma legible."""
# El diccionario que devuelve calcular_resumen() debe contener estas claves:
# Clave	Cálculo
# total	Número de servidores
# encendidos	Número de servidores encendidos
# apagados	Número de servidores apagados
# disponibilidad	(encendidos / total) * 100
# Condición importante: si no hay servidores o ninguno está encendido, no debe producirse una división por cero. En tal caso, el indicador que no se pueda calcular tomará el valor 0.0 en esta práctica.
def calcular_resumen(servidores):
    total = len(servidores)
    encendidos = len(filtrar_por_estado(servidores, "encendido"))
    apagados = len(filtrar_por_estado(servidores, "apagado"))
    if total == 0:
        disponibilidad = 0.0
    else:
        disponibilidad = (encendidos / total) * 100
    return {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponibilidad,
    }

def mostrar_resumen(servidores):
    resumen = calcular_resumen(servidores) 
    print (f"Total: {resumen['total']}")
    print (f"Encendidos: {resumen['encendidos']}")
    print (f"Apagados: {resumen['apagados']}")
    print (f"Disponibilidad: {resumen['disponibilidad']:.2f}%")

print("\n=== ESTADÍSTICAS GLOBALES ===")
mostrar_resumen(SERVIDORES)

print("\n=== ESTADÍSTICAS LISTA VACÍA ===")
mostrar_resumen([])

# Apartado 5. Amplia Estadísticas
# Amplia las funciones :
# def calcular_resumen(servidores):
#     """Devuelve un diccionario con las estadísticas globales."""
# def mostrar_resumen(servidores):
#     """Presenta las estadísticas de forma legible."""
# Para que el diccionario que devuelve calcular_resumen() añada a los valores anteriores el uso de cpu y RAM:
# Clave	Cálculo
# total	Número de servidores
# encendidos	Número de servidores encendidos
# apagados	Número de servidores apagados
# disponibilidad	(encendidos / total) * 100
# cpu_media	Media de CPU solo de servidores encendidos
# ram_media	Media de RAM solo de servidores encendidos
# Condición importante: si no hay servidores o ninguno está encendido, no debe producirse una división por cero. En tal caso, el indicador que no se pueda calcular tomará el valor 0.0 en esta práctica.
def calcular_resumen(servidores):
    total = len(servidores)
    lista_encendidos = filtrar_por_estado(servidores, "encendido")
    encendidos = len(lista_encendidos)
    apagados = len(filtrar_por_estado(servidores, "apagado"))
    if total == 0:
        disponibilidad = 0.0
    else:
        disponibilidad = (encendidos / total) * 100

    if encendidos == 0:
        cpu_media = 0.0
        ram_media = 0.0
    else:
        suma_cpu = 0 #Variable acumulativa. Voy a ir sumando el porcentaje de cpus de los servidores
        suma_ram = 0
        #suma_cpu = sum(servidor['cpu'] for servidor in lista_encendidos)
        #suma_ram = sum(servidor['ram'] for servidor in lista_encendidos)
        for servidor in lista_encendidos: #Recorro la lista de encendidos y voy sumando los porcentajes
            suma_cpu += servidor['cpu'] #El operador += es una forma corta de escribir suma_cpu = suma_cpu + servidor['cpu']. Empieza en 0 y en cada vuelta del bucle va sumando la CPU de cada servidor encendido.
            suma_ram += servidor['ram']
        cpu_media = suma_cpu / encendidos
        ram_media = suma_ram / encendidos
    return {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponibilidad,
        "cpu_media": cpu_media,
        "ram_media": ram_media,
    }

def mostrar_resumen(servidores):
    resumen = calcular_resumen(servidores) 
    print (f"Total: {resumen['total']}")
    print (f"Encendidos: {resumen['encendidos']}")
    print (f"Apagados: {resumen['apagados']}")
    print (f"Disponibilidad: {resumen['disponibilidad']:.2f}%")
    print(f"CPU Media: {resumen['cpu_media']:.2f}%")
    print(f"RAM Media: {resumen['ram_media']:.2f}%")
print("\n=== ESTADÍSTICAS GLOBALES ===")
mostrar_resumen(SERVIDORES)

print("\n=== ESTADÍSTICAS LISTA VACÍA ===")
mostrar_resumen([])

# Apartado 6. diccionarios anidados
# Objetivo: trabajar con valores almacenados en diccionarios dentro de otros diccionarios.
# Implementa:
# def mostrar_servicios(servidor):
#     """Muestra los servicios y su estado en un servidor."""
# def mostrar_servicios_empresa(servidores):
#     """Muestra los servicios y su estado de todos los servidores."""
# def contar_servicios_inactivos(servidores):
#     """Cuenta servicios inactivos en servidores encendidos.
#        y lo devuelve comoo resultado"""
# Requisitos:
# Tenga en cuenta que los equipos tienen distintos programas instalados.
# Cuenta los servicios marcados como inactivo, pero solo si su servidor está encendido.
# Comprobación: inicialmente hay 2 servicios inactivos en servidores encendidos: rsync en backup-01 y ssh en monitor-01. El servicio mariadb de db-02 no se cuenta porque el servidor está apagado.
def mostrar_servicios(servidor): #Muestra los servicios y su estado de un solo servidor
    print(f"Servicios de {servidor['nombre']} ({servidor['estado']}):")
    for servicio, estado in servidor['servicios'].items(): #Divide de cierto modo los valores como "ssh: activo" en dos
        print(f"  - {servicio}: {estado}")

def mostrar_servicios_empresa(servidores): #De todos los servidores
    if not servidores:
        print("No hay servidores aqui")
        return #Puedo uasr return en vez de else en casos como este
    for servidor in servidores:
        mostrar_servicios(servidor)

def contar_servicios_inactivos(servidores):
    inactivos = 0 #Ahora mismo, ninguno en inactivo
    for servidor in servidores: #Reviso ordenador por ordenador
        if servidor['estado'] == "encendido": #Si esta apagado, no miro
            servicios = servidor['servicios'] #Si esta encendido abro la lista de programas
            for nombre in servicios: #Ahora voy programa por programa
                if servicios[nombre] == "inactivo": #Compruebo cada programa, si esta inactivo...
                    inactivos += 1 #... lo sumo a la variable inactivos
    return inactivos


print("\n=== SERVICIOS DE UN SOLO SERVIDOR (web-01) ===")
mostrar_servicios(SERVIDORES[0])

print("\n=== SERVICIOS DE TODA LA EMPRESA ===")
mostrar_servicios_empresa(SERVIDORES)

print("\n=== SERVICIOS INACTIVOS EN SERVIDORES ENCENDIDOS ===")
total_inactivos = contar_servicios_inactivos(SERVIDORES)
print(f"Servicios inactivos en equipos encendidos: {total_inactivos}")

# Apartado 7. Modificar Estados
# def cambiar_estado(servidores, identificador, nuevo_estado):
#     """Simula un cambio entre 'encendido' y 'apagado'."""
# def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
#     """Simula un cambio entre 'activo' e 'inactivo'."""
# Cambiar el estado del servidor
# Los únicos nuevos estados permitidos son encendido y apagado.
# Si se recibe un estado distinto se genera una excepción del tipo ValueError("Estado de servidor no válido.")
# Si el identificador no existe se genera una excepción del tipo ValueError("No existe un servidor con ese ID.")
# Cambiar el estado de un servicio
# Solo se permiten servicios ya registrados en el equipo indicado.
# Solo puede modificarse un servicio si su servidor está encendido.
# Acepta exclusivamente activo o inactivo.
# Rechaza IDs, nombres de servicio o estados incorrectos mediante ValueError.
# Manejar las excepciones
# Cuando se llame a las funciones anteriores debe usar try / except ValueError para informar del problema y seguir trabajando. Evite que una entrada incorrecta cierre toda la aplicación.
def cambiar_estado(servidores, identificador, nuevo_estado):
    #Primero comprueba que los parametros son correctos
    if nuevo_estado != "encendido" and nuevo_estado != "apagado":
        raise ValueError("Estado no valido") #Si sale este error, para prevenir que explote sale este mensaje
    servidor = buscar_por_id(servidores, identificador)
    if servidor is None:
        raise ValueError("No existe un servidor con ese ID")
    servidor['estado'] = nuevo_estado

def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    if nuevo_estado != "activo" and nuevo_estado != "inactivo":
        raise ValueError("Estado de servicio no valido")
    servidor = buscar_por_id(servidores, identificador)
    if servidor is None:
        raise ValueError("No existe un servidor con ese ID")
    if servidor['estado'] != "encendido":
        raise ValueError("No se puede modificar un servidor apagado")
    if nombre_servicio not in servidor['servicios']:
        raise ValueError("El servicio no esta registrado")
    servidor["servicios"][nombre_servicio] = nuevo_estado
try:
    cambiar_estado(SERVIDORES, 104, "encendido")
    print("Estado del servidor 104 cambiado correctamente.")
except ValueError as error:
   print(f"Error: {error}")

try:
    cambiar_estado(SERVIDORES, 999, "encendido")  # ID que no existe
except ValueError as error: #Sin try / except en este caso, el archivo funcionaria pero no se haria ninguna referencia al error de este caso
    print(f"Error: {error}")

try:
    cambiar_servicio(SERVIDORES, 105, "rsync", "activo")
    print("Servicio rsync del servidor 105 activado.")
except ValueError as error:
    print(f"Error: {error}")


# Apartado 8. Menú e integración
# Objetivo: integrar las funciones creadas en un programa con interacción por teclado.
# Al terminar, el programa debe mostrar un menú equivalente a este:
# === CONSOLA DE INVENTARIO LINUX ===
# 1. Ver inventario
# 2. Buscar servidor por ID
# 3. Filtrar por rol
# 4. Resumen de la infraestructura
# 5. Ver servicios de un servidor
# 6. Cambiar estado de un servidor
# 7. Cambiar estado de un servicio
# 0. Salir
# Elige una opción:
# Requisitos:
# Presenta el menú hasta que se elija 0.
# Cada opción llama a funciones de apartados anteriores: no dupliques su lógica dentro del menú.
# Informa de opciones desconocidas y de entradas inválidas; después, vuelve a mostrar el menú.
# El programa arranca desde un bloque if __name__ == "__main__":.
# Al salir recuerda que los cambios no se conservan tras reiniciar el script.
def ejecutar_menu(servidores): #ejecuta un menu acerca del servidor escrito en el parametro
    while True: #Crea un bucle que se repite todo el rato
        print("\n=== CONSOLA DE INVENTARIO LINUX ===")
        print("1. Ver inventario")
        print("2. Buscar servidor por ID")
        print("3. Filtrar por rol")
        print("4. Resumen de la infraestructura")
        print("5. Ver servicios de un servidor")
        print("6. Cambiar estado de un servidor")
        print("7. Cambiar estado de un servicio")
        print("0. Salir")

        opcion = input("Eligue una opcion: ")

        if opcion == "1":
            mostrar_inventario(servidores)

        elif opcion == "2":
            try:
                identificador = int(input("Introduce el ID del servidor: "))
                encontrado = buscar_por_id(servidores, identificador)
                if encontrado is None:
                   print("No existe un servidor con ese ID")
                else:
                   mostrar_inventario(servidores)
            except ValueError:
                print("El ID tiene que ser un numero")
        
        elif opcion == "3":
            rol = input("Introduce un rol: ")
            filtrados = filtrar_por_rol(servidores, rol)
            mostrar_inventario(filtrados)
        
        elif opcion == "4":
            mostrar_resumen(servidores)
            print(f"Servicios inactivos (en encendidos): {contar_servicios_inactivos(servidores)}")

        elif opcion == "5":
            try:
                identificador = int(input("Introduce el ID del servidor: "))
                encontrado = buscar_por_id(servidores, identificador)
                if encontrado is None:
                    print("No existe un servidor con ese ID.")
                else:
                    mostrar_servicios(encontrado)
            except ValueError:
                print("Entrada inválida: el ID debe ser un número entero.")

        elif opcion == "6":
            try:
                identificador = int(input("Introduce el ID del servidor: "))
                nuevo_estado = input("Nuevo estado (encendido/apagado): ")
                cambiar_estado(servidores, identificador, nuevo_estado)
                print("Estado del servidor actualizado correctamente.")
            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "7":
            try:
                identificador = int(input("Introduce el ID del servidor: "))
                nombre_servicio = input("Nombre del servicio (ej. ssh, nginx, rsync): ")
                nuevo_estado = input("Nuevo estado (activo/inactivo): ")
                cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado)
                print("Estado del servicio actualizado correctamente.")
            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "0":
            print("Saliendo... Recuerda que los cambios no se conservan tras reiniciar el script.")
            break

        else:
            print("Opción no válida. Por favor, elige un número del 0 al 7.")


if __name__ == "__main__":
    ejecutar_menu(SERVIDORES)