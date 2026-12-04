# =============================================================================
# CHULETA PRÁCTICA DE PYTHON (LISTAS, DICCIONARIOS, EXCEPCIONES Y MENÚ)
# =============================================================================

# --- 0. DATOS DE EJEMPLO (Lista de diccionarios con diccionario anidado) ---
DATOS = [
    {
        "id": 101,
        "nombre": "item-01",
        "rol": "web",
        "estado": "encendido",
        "valor": 40,
        "subdatos": {"ssh": "activo", "nginx": "inactivo"},
    },
    {
        "id": 102,
        "nombre": "item-02",
        "rol": "bd",
        "estado": "apagado",
        "valor": 80,
        "subdatos": {"mariadb": "inactivo"},
    },
]


# --- 1. MOSTRAR (Lista vs. Un solo elemento) ---
def mostrar_todos(lista):
    if not lista:  # Comprueba si la lista está vacía (len == 0)
        print("No hay elementos.")
        return  # Salida temprana: evita poner 'else'

    for item in lista:  # Siempre usar el parámetro 'lista', NO la global 'DATOS'
        print(f"ID: {item['id']} | {item['nombre']} | {item['estado']} | {item['valor']}%")


# --- 2. BUSCAR UN ELEMENTO (Devuelve el diccionario o None) ---
def buscar_por_id(lista, objetivo):
    for item in lista:
        if item["id"] == objetivo:  # '==' para comparar
            return item  # Devuelve UN diccionario y corta el bucle
    return None  # Si termina el bucle sin encontrarlo


# --- 3. FILTRAR VARIOS ELEMENTOS (Devuelve una lista nueva) ---
def filtrar_por_campo(lista, valor_buscado):
    resultado = []  # Siempre crear lista vacía antes del for
    for item in lista:
        if item["estado"] == valor_buscado:
            resultado.append(item)
    return resultado


# --- 4. ESTADÍSTICAS, SUMAS Y MEDIAS ---
def calcular_media(lista):
    filtrados = filtrar_por_campo(lista, "encendido")  # Reutilizar funciones
    total = len(filtrados)

    if total == 0:  # Evitar ZeroDivisionError al dividir por 0
        return 0.0

    suma = 0  # SIEMPRE inicializar a 0 antes del for (evita UnboundLocalError)
    for item in filtrados:
        suma += item["valor"]

    return suma / total
    # Truco para mostrar con 2 decimales: print(f"Media: {media:.2f}%")


# --- 5. DICCIONARIOS ANIDADOS (Recorrer claves que cambian en cada item) ---
def mostrar_subdatos(item):  # Recibe UN diccionario, NO la lista entera
    print(f"Subdatos de {item['nombre']}:")

    # Forma A (con .items): saca clave y valor a la vez
    for clave, estado in item["subdatos"].items():
        print(f"  - {clave}: {estado}")

    # Forma B (clásica, sin .items):
    # sub = item["subdatos"]
    # for clave in sub:
    #     print(f"  - {clave}: {sub[clave]}")


def contar_en_anidados(lista):
    contador = 0
    for item in lista:
        if item["estado"] == "encendido":
            sub = item["subdatos"]
            for clave in sub:
                if sub[clave] == "inactivo":
                    contador += 1
    return contador


# --- 6. VALIDAR Y MODIFICAR (Aquí va 'raise ValueError') ---
def cambiar_estado(lista, objetivo, nuevo_estado):
    # 1. Validar opciones permitidas
    if nuevo_estado != "encendido" and nuevo_estado != "apagado":
        raise ValueError("Estado no válido.")

    # 2. Validar que existe el ID
    item = buscar_por_id(lista, objetivo)
    if item is None:
        raise ValueError("No existe ese ID.")

    # 3. Sobrescribir valor en el diccionario ('=' modifica, '==' compara)
    item["estado"] = nuevo_estado


def cambiar_subdato(lista, objetivo, clave, nuevo_estado):
    if nuevo_estado != "activo" and nuevo_estado != "inactivo":
        raise ValueError("Estado de subdato no válido.")

    item = buscar_por_id(lista, objetivo)
    if item is None:
        raise ValueError("No existe ese ID.")

    if item["estado"] != "encendido":
        raise ValueError("No se puede modificar si está apagado.")

    if clave not in item["subdatos"]:  # Comprobar si la clave existe en el dict
        raise ValueError("Ese subdato no existe en este elemento.")

    item["subdatos"][clave] = nuevo_estado  # Modificar dentro del diccionario anidado


# --- 7. MENÚ INTERACTIVO (Aquí va 'try / except' para que no se cierre) ---
def ejecutar_menu(lista):
    while True:
        print("\n=== MENÚ ===")
        print("1. Ver todos")
        print("2. Buscar por ID")
        print("3. Cambiar estado")
        print("0. Salir")

        opcion = input("Elige una opción: ")  # input() SIEMPRE devuelve texto (str)

        if opcion == "1":
            mostrar_todos(lista)

        elif opcion == "2":
            try:
                num = int(input("ID: "))  # Convertir a int dentro del try
                encontrado = buscar_por_id(lista, num)
                if encontrado is None:
                    print("No encontrado.")
                else:
                    # Envolver en [ ] si la función espera una lista
                    mostrar_todos([encontrado])
            except ValueError:
                print("Error: el ID debe ser un número entero.")

        elif opcion == "3":
            try:
                num = int(input("ID: "))
                estado = input("Nuevo estado (encendido/apagado): ")
                cambiar_estado(lista, num, estado)
                print("Cambiado correctamente.")
            except ValueError as error:  # 'as error' guarda el texto del raise
                print(f"Error: {error}")

        elif opcion == "0":
            print("Saliendo...")
            break  # Rompe el while True

        else:
            print("Opción no válida.")


# --- 8.