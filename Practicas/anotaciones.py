PRODUCTOS_EJEMPLO = [
    {
        "id": 1, "title": "Router", "category": "redes",
        "price": 80.0, "stock": 2, "rating": 2.5,
        "tags": ["wifi", "redes"],
        "dimensions": {"width": 20, "height": 5, "depth": 15},
        "reviews": [{"rating": 5}, {"rating": 3}, {"rating": 4}],
    },
    {
        "id": 2, "title": "Switch", "category": "redes",
        "price": 120.0, "stock": 0, "rating": 4.1,
        "tags": [], "dimensions": {}, "reviews": [],
    },
    {
        "id": 3, "title": "UPS", "category": "energia",
        "price": 100.0, "stock": 9, "rating": 4.5,
        "tags": ["rack"], "dimensions": {},
        "reviews": [{"rating": 2}, {"rating": 5}],
    },
]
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

# --- BÚSQUEDA PARCIAL DE TEXTO (Sin distinguir mayúsculas/minúsculas) ---
def buscar_por_titulo(productos, texto):
    resultado = []
    texto_limpio = texto.strip().lower()  # Quita espacios a los lados (strip) y pasa a minúsculas (lower)

    for producto in productos:
        titulo = producto["title"].lower()
        if texto_limpio in titulo:  # 'in' comprueba si el texto está CONTENIDO (no exacto)
            resultado.append(producto) #El resultado se guarda dentro de la lista con append

    return resultado


# --- FILTROS COMBINABLES CON PARÁMETROS OPCIONALES (Lógica Y) ---
def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False):
    resultado = []

    for producto in productos:
        # Filtro 1: Categoría (coincidencia exacta, ignorando mayúsculas)
        if categoria is not None:
            if producto["category"].lower() != categoria.strip().lower():
                continue  # Descarta este producto y salta al siguiente del for

        # Filtro 2: Precio máximo (incluido en el rango -> válido si es <= precio_max)
        if precio_max is not None:
            if producto["price"] > precio_max:
                continue  # Si se pasa de precio, lo descarta

        # Filtro 3: Solo disponibles (stock > 0)
        if solo_disponibles:
            if producto["stock"] <= 0:
                continue  # Si no hay stock, lo descarta

        # Si ha sobrevivido a todos los filtros activos, se añade
        resultado.append(producto)

    return resultado

# Otra forma de hacerlo
def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False):
    resultado = []

    for producto in productos:
        cumple = True  # Empezamos dando por hecho que el producto sirve

        # Control 1: ¿Se ha activado el filtro de categoría?
        if categoria is not None:
            if producto["category"].lower() != categoria.strip().lower():
                cumple = False  # No es de esa categoría -> descartado

        # Control 2: ¿Se ha activado el filtro de precio máximo?
        if precio_max is not None:
            if producto["price"] > precio_max:
                cumple = False  # Es más caro que el máximo -> descartado

        # Control 3: ¿Se ha activado el filtro de solo disponibles?
        if solo_disponibles:
            if producto["stock"] <= 0:
                cumple = False  # No queda stock -> descartado

        # Si ha sobrevivido a los 3 controles en True, lo guardamos
        if cumple:
            resultado.append(producto)

    return resultado

# =============================================================================
# APARTADO 4: ESTADÍSTICAS (Máximo, media redondeada y conteo por categoría)
# =============================================================================

def calcular_estadisticas(productos):
    # 1. PROTECCIÓN PARA LISTA VACÍA
    # Si la lista llega vacía ([]), salimos aquí para evitar dos errores:
    # - Error al intentar leer productos[0] (no existe el primer elemento)
    # - ZeroDivisionError al dividir entre 0 para sacar la media
    if not productos:
        return {
            "total": 0,
            "precio_medio": 0.0,
            "mas_caro": None,
            "unidades_en_stock": 0,
            "por_categoria": {},
        }

    # 2. INICIALIZAR VARIABLES ANTES DEL BUCLE (evita UnboundLocalError)
    total = len(productos)
    suma_precios = 0.0
    unidades_en_stock = 0
    mas_caro = productos[0]  # Suponemos al inicio que el primer producto es el más caro
    por_categoria = {}       # Diccionario vacío donde iremos contando: {"categoria": cantidad}

    # 3. RECORRER TODOS LOS PRODUCTOS UNO A UNO
    for producto in productos:
        # Sumamos precio y stock a sus acumuladores
        suma_precios += producto["price"]
        unidades_en_stock += producto["stock"]

        # BUSCAR EL MÁXIMO:
        # Comparamos el precio del producto actual con el del ganador provisional.
        # Si es mayor, guardamos el diccionario ENTERO de este producto como nuevo mas_caro.
        if producto["price"] > mas_caro["price"]:
            mas_caro = producto

        # CONTAR POR CATEGORÍA (agrupar en un diccionario):
        cat = producto["category"]
        if cat in por_categoria:
            por_categoria[cat] += 1  # Si la categoría ya existía, sumamos 1
        else:
            por_categoria[cat] = 1   # Si es la primera vez que sale, la creamos con valor 1

        # (Alternativa corta a las 4 líneas de arriba usando .get():)
        # por_categoria[cat] = por_categoria.get(cat, 0) + 1

    # 4. CALCULAR LA MEDIA REDONDEADA A 2 DECIMALES
    # round(numero, 2) devuelve el número ya redondeado (no es solo visual como :.2f)
    precio_medio = round(suma_precios / total, 2)

    # 5. DEVOLVER TODO EMPAQUETADO EN UN DICCIONARIO
    return {
        "total": total,
        "precio_medio": precio_medio,
        "mas_caro": mas_caro,
        "unidades_en_stock": unidades_en_stock,
        "por_categoria": por_categoria,
    }


def mostrar_estadisticas(stats):
    """Muestra por pantalla el diccionario que devuelve calcular_estadisticas()."""
    print(f"Total de productos: {stats['total']}")
    print(f"Precio medio: {stats['precio_medio']} €")
    print(f"Unidades en stock: {stats['unidades_en_stock']}")

    # Como 'mas_caro' puede ser None si la lista estaba vacía, lo comprobamos antes
    if stats["mas_caro"] is None:
        print("Producto más caro: Ninguno")
    else:
        caro = stats["mas_caro"]  # Sacamos el diccionario del producto ganador
        print(f"Producto más caro: {caro['title']} ({caro['price']} €)")

    # Recorremos el diccionario de categorías con .items() para sacar nombre y cantidad
    print("Productos por categoría:")
    for categoria, cantidad in stats["por_categoria"].items():
        print(f"  - {categoria}: {cantidad}")

# =============================================================================
# ANÁLISIS DE LISTAS Y DICCIONARIOS ANIDADOS (Usando .get() para datos incompletos)
# =============================================================================

def analizar_reviews(producto):
    # Recibe UN solo producto (diccionario), NO la lista entera.
    # Usamos .get("reviews", []) por si al producto le falta la clave "reviews"
    resenas = producto.get("reviews", []) # Busca "tags". Si existe, dame lo que haya dentro. Si NO existe, no rompas el programa

    # 1. PROTECCIÓN SI NO HAY RESEÑAS (lista vacía)
    # Evita dividir entre 0 y devuelve media_reviews como None (lo pide el enunciado)
    if not resenas:
        return {
            "num_reviews": 0,
            "media_reviews": None,
            "positivas": 0,
        }

    # 2. RECORRER LA LISTA DE RESEÑAS (cada reseña es un diccionario)
    num_reviews = len(resenas)
    suma_ratings = 0
    positivas = 0

    for resena in resenas:
        puntuacion = resena["rating"]  # Sacamos la nota de ESTA reseña (NO producto["rating"])
        suma_ratings += puntuacion

        # Contamos las reseñas con puntuación 4 o 5
        if puntuacion == 4 or puntuacion == 5:  # También vale: if puntuacion >= 4:
            positivas += 1

    # 3. CALCULAR LA MEDIA REDONDEADA A 2 DECIMALES
    media_reviews = round(suma_ratings / num_reviews, 2)

    return {
        "num_reviews": num_reviews,
        "media_reviews": media_reviews,
        "positivas": positivas,
    }


def mostrar_ficha(producto):
    # Recibe UN solo producto (diccionario) y muestra todos sus datos + resumen de reseñas
    print(f"=== FICHA DEL PRODUCTO (ID: {producto['id']}) ===")
    print(f"Título: {producto['title']}")
    print(f"Precio: {producto['price']} € | Stock: {producto['stock']}")

    # 1. ETIQUETAS (lista dentro del diccionario -> puede faltar o estar vacía)
    tags = producto.get("tags", [])
    if not tags:
        print("Etiquetas: Sin etiquetas")
    else:
        # ", ".join(tags) une una lista de textos separados por coma: ["a", "b"] -> "a, b"
        print(f"Etiquetas: {', '.join(tags)}")

    # 2. DIMENSIONES (diccionario dentro del diccionario -> puede faltar entero o solo 1 medida)
    medidas = producto.get("dimensions", {})
    if not medidas:
        print("Dimensiones: No disponibles")
    else:
        # Usamos .get() en cada medida por si falta alguna (como 'depth' en LISTA_dummy)
        ancho = medidas.get("width", "N/D")
        alto = medidas.get("height", "N/D")
        profundo = medidas.get("depth", "N/D")
        print(f"Dimensiones (ancho x alto x profundo): {ancho} x {alto} x {profundo}")

    # 3. RESUMEN DE RESEÑAS (reutilizamos la función anterior)
    resumen = analizar_reviews(producto)
    print(f"Número de reseñas: {resumen['num_reviews']}")
    if resumen["media_reviews"] is None:
        print("Media de reseñas: Sin reseñas")
    else:
        print(f"Media de reseñas: {resumen['media_reviews']} (Positivas 4-5: {resumen['positivas']})")

# =============================================================================
# APARTADO 6: DETECTAR INCIDENCIAS (Crear una lista nueva de diccionarios)
# =============================================================================

def generar_alertas(productos, umbral=5):
    # 1. VALIDAR EL UMBRAL (admite 0 o positivos, pero no negativos)
    if umbral < 0:
        raise ValueError("El umbral no puede ser negativo.")

    alertas = []  # Lista vacía donde iremos metiendo los diccionarios de alerta

    # 2. RECORRER EL CATÁLOGO
    for producto in productos:
        # --- BLOQUE A: ALERTAS DE STOCK (Excluyentes -> if / elif) ---
        # Usamos if/elif para que un producto agotado NO genere también STOCK_BAJO
        if producto["stock"] == 0:
            alertas.append({
                "id_producto": producto["id"],
                "titulo": producto["title"],
                "tipo": "AGOTADO",
                "mensaje": "Producto sin stock disponible.",
            })
        elif 0 < producto["stock"] <= umbral:
            alertas.append({
                "id_producto": producto["id"],
                "titulo": producto["title"],
                "tipo": "STOCK_BAJO",
                "mensaje": f"Quedan solo {producto['stock']} unidades (umbral: {umbral}).",
            })

        # --- BLOQUE B: ALERTA DE VALORACIÓN (Independiente -> otro 'if' aparte) ---
        # Al ser un 'if' separado (y NO un 'elif'), un mismo producto puede
        # llevarse una alerta de stock Y ADEMÁS otra de valoración baja.
        if producto["rating"] < 3.0:
            alertas.append({
                "id_producto": producto["id"],
                "titulo": producto["title"],
                "tipo": "VALORACION_BAJA",
                "mensaje": f"Valoración baja ({producto['rating']}).",
            })

    return alertas


# --- Ejemplo de cómo se muestra (viene en el enunciado) ---
# alertas = generar_alertas(PRODUCTOS_EJEMPLO, umbral=5)
# for alerta in alertas:
#     print(alerta["tipo"], alerta["titulo"], alerta["mensaje"])

# =============================================================================
# APARTADO 8: MENÚ PRINCIPAL (Con entradas opcionales y try/except)
# =============================================================================

def ejecutar_menu(productos):
    while True:
        print("\n=========== CENTRO DE CONTROL: DUMMYJSON ===========")
        print("1. Mostrar catálogo")
        print("2. Buscar por título")
        print("3. Filtrar por categoría, precio y disponibilidad")
        print("4. Mostrar estadísticas")
        print("5. Consultar ficha detallada")
        print("6. Mostrar alertas")
        print("0. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            mostrar_productos(productos)

        elif opcion == "2":
            texto = input("Introduce texto a buscar en el título: ")
            encontrados = buscar_por_titulo(productos, texto)
            mostrar_productos(encontrados)

        elif opcion == "3":
            # --- ENTRADAS OPCIONALES (pulsar Enter para dejar sin filtro) ---
            cat_input = input("Categoría (Enter para cualquiera): ").strip()
            # Si el usuario no escribió nada (""), pasamos None para apagar el filtro
            categoria = cat_input if cat_input != "" else None

            precio_input = input("Precio máximo (Enter para sin límite): ").strip()
            precio_max = None
            if precio_input != "":
                try:
                    precio_max = float(precio_input)  # float() admite decimales (ej: 19.99)
                except ValueError:
                    print("Error: el precio debe ser un número.")
                    continue  # Vuelve al inicio del while (muestra el menú otra vez)

            disp_input = input("¿Solo disponibles? (s/n): ").strip().lower()
            solo_disponibles = (disp_input == "s")  # Devuelve True si escribió 's', False si no

            filtrados = filtrar_productos(
                productos,
                categoria=categoria,
                precio_max=precio_max,
                solo_disponibles=solo_disponibles,
            )
            mostrar_productos(filtrados)

        elif opcion == "4":
            stats = calcular_estadisticas(productos)
            mostrar_estadisticas(stats)

        elif opcion == "5":
            try:
                id_buscado = int(input("Introduce el ID del producto: "))
                producto = buscar_por_id(productos, id_buscado)
                if producto is None:
                    print("No existe ningún producto con ese ID.")
                else:
                    mostrar_ficha(producto)
            except ValueError:
                print("Error: el ID debe ser un número entero.")

        elif opcion == "6":
            umbral_input = input("Umbral de stock bajo (Enter para usar 5): ").strip()
            try:
                # Si pulsa Enter usa 5 por defecto; si escribe algo, lo convierte a int
                umbral = 5 if umbral_input == "" else int(umbral_input)
                alertas = generar_alertas(productos, umbral=umbral)

                if not alertas:
                    print("No hay alertas activas.")
                else:
                    for alerta in alertas:
                        print(f"[{alerta['tipo']}] {alerta['titulo']}: {alerta['mensaje']}")
            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "0":
            print("Saliendo del centro de control...")
            break

        else:
            print("Opción no válida. Elige un número del 0 al 6.")


if __name__ == "__main__":
    ejecutar_menu(PRODUCTOS_EJEMPLO)