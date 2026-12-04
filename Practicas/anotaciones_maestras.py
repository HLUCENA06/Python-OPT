# =============================================================================
# CHULETA MAESTRA DE EXAMEN PRÁCTICO DE PYTHON
# =============================================================================
# ÍNDICE PARA BUSCAR RÁPIDO CON CTRL + F:
#   [DATOS]        -> Estructura de ejemplo (con trampas de claves que faltan)
#   [GET]          -> Lectura segura con .get() y .join()
#   [MOSTRAR]      -> Imprimir listas, 1 elemento, decimales :.2f
#   [BUSCAR]       -> Buscar 1 por ID (dict o None) y búsqueda parcial de texto
#   [FILTRAR]      -> Filtro simple y filtros combinables (=None / =False)
#   [ESTADISTICAS] -> Suma, media con round(), máximo, mínimo y contar categorías
#   [ANIDADOS]     -> Recorrer listas de dicts (reviews) y dicts internos (.items)
#   [ALERTAS]      -> Crear lista nueva de dicts (if/elif vs if separado)
#   [ORDENAR]      -> Ordenar listas de diccionarios (ascendente / descendente)
#   [MODIFICAR]    -> Validar con raise ValueError, editar, añadir y borrar
#   [MENU]         -> while True, inputs opcionales, try/except y __main__
#   [TRAMPAS]      -> Las 12 trampas típicas de examen que quitan puntos
#   [ERRORES]      -> Traductor rápido de errores rojos en consola
# =============================================================================


# =============================================================================
# [DATOS] 0. DATOS DE EJEMPLO (Incluye casos trampa: listas vacías y claves faltantes)
# =============================================================================
PRODUCTOS = [
    {
        "id": 1,
        "title": "Router WiFi Pro",
        "category": "redes",
        "price": 80.0,
        "stock": 2,
        "rating": 2.5,
        "tags": ["wifi", "redes"],
        "dimensions": {"width": 20, "height": 5, "depth": 15},
        "servicios": {"ssh": "activo", "web": "inactivo"},
        "reviews": [{"rating": 5}, {"rating": 3}, {"rating": 4}],
    },
    {
        "id": 2,
        "title": "Switch 24 Puertos",
        "category": "redes",
        "price": 120.0,
        "stock": 0,                      # TRAMPA: stock en 0 (agotado)
        "rating": 4.1,
        "tags": [],                      # TRAMPA: lista vacía
        "dimensions": {"width": 30},     # TRAMPA: faltan height y depth
        "servicios": {"ssh": "inactivo"},
        "reviews": [],                   # TRAMPA: sin reseñas (ojo dividir por 0)
    },
    {
        "id": 3,
        "title": "UPS Rack 1500",
        "category": "energia",
        "price": 100.0,
        "stock": 9,
        "rating": 4.5,
        # TRAMPA: faltan las claves "tags", "dimensions" y "servicios" enteras
        "reviews": [{"rating": 2}, {"rating": 5}],
    },
]


# =============================================================================
# [GET] 1. LECTURA SEGURA (.get) Y UNIR LISTAS DE TEXTO (.join)
# =============================================================================
def ejemplo_lectura_segura(producto):
    # producto["tags"] -> SI FALTA LA CLAVE, EXPLOTA CON KeyError.
    # producto.get("clave", plan_B) -> Si existe da el valor; si falta, da plan_B.

    # Plan B si esperas una LISTA: lista vacía []
    tags = producto.get("tags", [])

    # Plan B si esperas un DICCIONARIO: diccionario vacío {}
    dims = producto.get("dimensions", {})

    # .get() ENCADENADO: primero saco el diccionario 'dims', luego busco dentro
    # Plan B si esperas texto o número para mostrar: "N/D" (o 0 si vas a sumar)
    ancho = dims.get("width", "N/D")
    alto = dims.get("height", "N/D")
    profundo = dims.get("depth", "N/D")

    # .join() convierte ["wifi", "redes"] en "wifi, redes" (sin corchetes ni comillas)
    # Si la lista está vacía [], devuelve ""
    texto_tags = ", ".join(tags) if tags else "Sin etiquetas"

    print(f"Tags: {texto_tags} | Medidas: {ancho}x{alto}x{profundo}")


# =============================================================================
# [MOSTRAR] 2. MOSTRAR DATOS (Imprimir listas, decimales y salida temprana)
# =============================================================================
def mostrar_productos(productos):
    # IMPORTANTE: Usa siempre el parámetro en minúscula ('productos'),
    # NUNCA la variable global de arriba ('PRODUCTOS').

    # Comprobar si la lista está vacía (equivale a: if len(productos) == 0:)
    if not productos:
        print("No hay productos para mostrar.")
        return  # Corta la función aquí mismo (así no hace falta escribir 'else')

    # Recorremos la lista sacando UN diccionario en cada vuelta
    for p in productos:
        # {p['price']:.2f} formatea el número VISUALMENTE con 2 decimales (80.0 -> 80.00)
        # {p['id']:<4} alinea a la izquierda ocupando 4 espacios (opcional, queda limpio)
        print(
            f"ID: {p['id']:<3} | {p['title']:<20} | "
            f"Cat: {p['category']:<8} | Precio: {p['price']:.2f} € | Stock: {p['stock']}"
        )


# =============================================================================
# [BUSCAR] 3. BUSCAR UN ELEMENTO POR ID Y BUSCAR POR TEXTO PARCIAL
# =============================================================================
def buscar_por_id(productos, id_buscado):
    """Devuelve UN diccionario si encuentra el ID, o None si no existe."""
    for producto in productos:
        if producto["id"] == id_buscado:  # '==' compara (NO confundir con '=')
            return producto               # Lo encontró -> lo devuelve y termina el bucle
    return None  # Solo llega aquí si terminó todo el bucle sin encontrarlo


def buscar_por_titulo(productos, texto):
    """Devuelve una LISTA NUEVA con los productos cuyo título contiene el texto."""
    resultado = []  # Siempre crear lista vacía nueva (NO modificar la original)

    # .strip() quita espacios a los lados (" router " -> "router")
    # .lower() pasa a minúsculas ("Router" -> "router") para ignorar mayúsculas
    texto_limpio = texto.strip().lower()

    for producto in productos:
        titulo_limpio = producto["title"].lower()

        # 'in' comprueba si está CONTENIDO (ej: "rout" in "router wifi" -> True)
        # Nota: "" in cualquier_texto SIEMPRE es True (si pasan "", devuelve todos)
        if texto_limpio in titulo_limpio:
            resultado.append(producto)

    return resultado


# =============================================================================
# [FILTRAR] 4. FILTRO SIMPLE Y FILTROS COMBINABLES (Parámetros opcionales)
# =============================================================================
def filtrar_por_categoria_simple(productos, categoria):
    """Plantilla básica para un solo filtro exacto."""
    resultado = []
    cat_limpia = categoria.strip().lower()

    for producto in productos:
        if producto["category"].lower() == cat_limpia:  # '==' para coincidencia exacta
            resultado.append(producto)

    return resultado


def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False):
    """
    Filtros combinables con lógica Y (debe cumplir TODOS los filtros activos).
    Los '=None' y '=False' hacen que los parámetros sean OPCIONALES (apagados por defecto).
    Se puede llamar así:
      filtrar_productos(productos, precio_max=100)
      filtrar_productos(productos, categoria="redes", solo_disponibles=True)
    """
    resultado = []

    for producto in productos:
        cumple = True  # Empezamos dando luz verde al producto

        # CONTROL 1: ¿Está activado el filtro de categoría?
        if categoria is not None:
            # Si NO coincide la categoría, le ponemos luz roja
            if producto["category"].lower() != categoria.strip().lower():
                cumple = False

        # CONTROL 2: ¿Está activado el filtro de precio máximo?
        if precio_max is not None:
            # Si "incluido en el rango", el válido es <= precio_max -> falla si es >
            if producto["price"] > precio_max:
                cumple = False

        # CONTROL 3: ¿Está activado el filtro de solo disponibles?
        if solo_disponibles:  # Equivale a: if solo_disponibles == True:
            if producto["stock"] <= 0:
                cumple = False

        # Solo añadimos el producto si ha sobrevivido a TODOS los controles en True
        if cumple:
            resultado.append(producto)

    return resultado


# =============================================================================
# [ESTADISTICAS] 5. SUMAS, MEDIAS, MÁXIMO, MÍNIMO Y CONTAR POR CATEGORÍA
# =============================================================================
def calcular_estadisticas(productos):
    """Devuelve un diccionario resumen. Funciona también si la lista llega vacía []."""
    # 1. PROTECCIÓN OBLIGATORIA PARA LISTA VACÍA
    # Evita IndexError en productos[0] y ZeroDivisionError al dividir entre 0
    if not productos:
        return {
            "total": 0,
            "precio_medio": 0.0,
            "mas_caro": None,
            "mas_barato": None,
            "unidades_en_stock": 0,
            "por_categoria": {},
        }

    # 2. INICIALIZAR VARIABLES ANTES DEL BUCLE (evita UnboundLocalError)
    total = len(productos)
    suma_precios = 0.0
    unidades_en_stock = 0
    mas_caro = productos[0]    # Ganador provisional del máximo: el primer elemento
    mas_barato = productos[0]  # Ganador provisional del mínimo: el primer elemento
    por_categoria = {}         # Hoja en blanco para ir contando {"redes": 2, ...}

    # 3. RECORRER Y ACUMULAR
    for producto in productos:
        suma_precios += producto["price"]
        unidades_en_stock += producto["stock"]

        # MÁXIMO: si el actual supera al ganador, guardamos el diccionario ENTERO
        if producto["price"] > mas_caro["price"]:
            mas_caro = producto

        # MÍNIMO: igual, pero con '<'
        if producto["price"] < mas_barato["price"]:
            mas_barato = producto

        # CONTAR FRECUENCIAS (agrupar por categoría)
        cat = producto["category"]
        if cat in por_categoria:
            por_categoria[cat] += 1  # Si ya existe esa clave, le suma 1
        else:
            por_categoria[cat] = 1   # Si es la primera vez que sale, la crea con 1

        # (Versión corta de 1 línea equivalente usando .get():)
        # por_categoria[cat] = por_categoria.get(cat, 0) + 1

    # 4. MEDIA REDONDEADA REAL (round devuelve el número redondeado; :.2f solo imprime)
    precio_medio = round(suma_precios / total, 2)

    # 5. DEVOLVER DICCIONARIO (sin imprimir nada dentro de funciones de cálculo)
    return {
        "total": total,
        "precio_medio": precio_medio,
        "mas_caro": mas_caro,
        "mas_barato": mas_barato,
        "unidades_en_stock": unidades_en_stock,
        "por_categoria": por_categoria,
    }


def mostrar_estadisticas(stats):
    """Función separada solo para imprimir el diccionario de estadísticas."""
    print(f"Total productos: {stats['total']}")
    print(f"Precio medio: {stats['precio_medio']} €")
    print(f"Unidades en stock: {stats['unidades_en_stock']}")

    # Siempre comprobar 'is None' antes de intentar leer ['title']
    if stats["mas_caro"] is None:
        print("Más caro: Ninguno")
    else:
        print(f"Más caro: {stats['mas_caro']['title']} ({stats['mas_caro']['price']} €)")

    print("Por categoría:")
    for categoria, cantidad in stats["por_categoria"].items():
        print(f"  - {categoria}: {cantidad}")


# =============================================================================
# [ANIDADOS] 6. LISTAS Y DICCIONARIOS ANIDADOS (reviews, dimensions, servicios)
# =============================================================================
def analizar_reviews(producto):
    """Recibe UN solo producto (diccionario) y analiza su lista interna 'reviews'."""
    # Usamos .get("reviews", []) por si al producto le falta la clave entera
    resenas = producto.get("reviews", [])

    # Si la lista está vacía, devolvemos None en la media (nunca dividir entre 0)
    if not resenas:
        return {
            "num_reviews": 0,
            "media_reviews": None,
            "positivas": 0,
        }

    num_reviews = len(resenas)
    suma = 0
    positivas = 0

    for resena in resenas:
        # OJO TRAMPA: leemos resena["rating"], NO producto["rating"]
        nota = resena["rating"]
        suma += nota
        if nota >= 4:  # Puntuación 4 o 5
            positivas += 1

    return {
        "num_reviews": num_reviews,
        "media_reviews": round(suma / num_reviews, 2),
        "positivas": positivas,
    }


def mostrar_ficha(producto):
    """Recibe UN solo producto y enseña todos sus campos (incluidos los anidados)."""
    print(f"\n=== FICHA: {producto['title']} (ID: {producto['id']}) ===")
    print(f"Precio: {producto['price']:.2f} € | Stock: {producto['stock']}")

    # 1. Lista anidada (tags)
    tags = producto.get("tags", [])
    print(f"Etiquetas: {', '.join(tags) if tags else 'Sin etiquetas'}")

    # 2. Diccionario anidado con claves fijas (dimensions)
    medidas = producto.get("dimensions", {})
    if not medidas:
        print("Dimensiones: No disponibles")
    else:
        w = medidas.get("width", "N/D")
        h = medidas.get("height", "N/D")
        d = medidas.get("depth", "N/D")
        print(f"Dimensiones: {w} x {h} x {d}")

    # 3. Diccionario anidado con claves variables (servicios) -> usar .items()
    servicios = producto.get("servicios", {})
    if not servicios:
        print("Servicios: Ninguno")
    else:
        print("Servicios:")
        for nombre_serv, estado in servicios.items():  # ¡NO olvidar .items()!
            print(f"  - {nombre_serv}: {estado}")

    # 4. Reutilizar función anterior para las reseñas
    resumen = analizar_reviews(producto)
    if resumen["media_reviews"] is None:
        print("Reseñas: 0 (sin valoraciones)")
    else:
        print(
            f"Reseñas: {resumen['num_reviews']} | "
            f"Media: {resumen['media_reviews']} | Positivas (4-5): {resumen['positivas']}"
        )


def contar_subclaves_en_todos(productos, estado_buscado="inactivo"):
    """Ejemplo de DOBLE BUCLE: recorrer lista de dicts + diccionario interno."""
    contador = 0
    for producto in productos:
        servicios = producto.get("servicios", {})  # Seguro si falta "servicios"
        for nombre, estado in servicios.items():
            if estado == estado_buscado:
                contador += 1
    return contador


# =============================================================================
# [ALERTAS] 7. GENERAR LISTA NUEVA DE DICCIONARIOS (if/elif vs if separado)
# =============================================================================
def generar_alertas(productos, umbral=5):
    """
    umbral=5 es el valor por defecto si no pasan nada al llamar a la función.
    Devuelve una lista nueva donde cada elemento es un diccionario de alerta.
    """
    # Validamos que el umbral no sea negativo
    if umbral < 0:
        raise ValueError("El umbral no puede ser negativo.")

    alertas = []

    for producto in productos:
        # BLOQUE A (EXCLUYENTE -> if / elif):
        # Un producto agotado (stock == 0) NO debe generar también STOCK_BAJO.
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
                "mensaje": f"Quedan solo {producto['stock']} unidades (umbral {umbral}).",
            })

        # BLOQUE B (INDEPENDIENTE -> nuevo 'if' aparte, NO 'elif'):
        # Así un mismo producto puede llevarse alerta de stock Y alerta de valoración.
        if producto["rating"] < 3.0:
            alertas.append({
                "id_producto": producto["id"],
                "titulo": producto["title"],
                "tipo": "VALORACION_BAJA",
                "mensaje": f"Valoración baja ({producto['rating']}).",
            })

    return alertas


# =============================================================================
# [ORDENAR] 8. ORDENAR LISTAS DE DICCIONARIOS (¡Muy común en exámenes!)
# =============================================================================
def obtener_precio(producto):
    """Función auxiliar (por si no te acuerdas de escribir 'lambda')."""
    return producto["price"]


def ordenar_productos(productos, campo="price", descendente=False):
    """
    Devuelve una LISTA NUEVA ordenada SIN modificar la lista original.
    - sorted(...) crea una lista nueva (seguro).
    - lista.sort(...) modifica la lista original en sitio (peligroso si piden no modificar).
    """
    # Forma 1 (profesional con lambda):
    # lambda p: p[campo] -> le dice a Python qué valor mirar dentro de cada diccionario
    return sorted(productos, key=lambda p: p[campo], reverse=descendente)

    # Forma 2 (sin lambda, usando la función auxiliar de arriba):
    # return sorted(productos, key=obtener_precio, reverse=descendente)

    # Ejemplo de uso:
    # mas_caros_primero = ordenar_productos(PRODUCTOS, campo="price", descendente=True)
    # top_3 = mas_caros_primero[:3]   # Slicing [:3] coge solo los 3 primeros


# =============================================================================
# [MODIFICAR] 9. VALIDAR CON raise ValueError, EDITAR, AÑADIR Y BORRAR
# =============================================================================
# REGLA DE ORO:
# - 'raise ValueError("mensaje")' va DENTRO de las funciones (lanza la alerta).
# - 'try / except ValueError as error:' va FUERA, en el menú (atrapa la alerta).

def actualizar_stock(productos, id_producto, nuevo_stock):
    """Valida las reglas y modifica el diccionario directamente en memoria."""
    # Portero 1: validar que el valor cumpla las reglas del negocio
    if nuevo_stock < 0:
        raise ValueError("El stock no puede ser negativo.")

    # Portero 2: validar que el producto existe
    producto = buscar_por_id(productos, id_producto)
    if producto is None:
        raise ValueError(f"No existe ningún producto con ID {id_producto}.")

    # Modificación real: UN SOLO '=' sobrescribe el valor en el diccionario original
    # No hace falta 'return' porque los diccionarios se modifican en directo en memoria
    producto["stock"] = nuevo_stock


def cambiar_servicio(productos, id_producto, nombre_servicio, nuevo_estado):
    """Ejemplo de validación y edición dentro de un DICCIONARIO ANIDADO."""
    # Comprobar si está en una lista/tupla de valores permitidos (más limpio que varios !=)
    if nuevo_estado not in ("activo", "inactivo"):
        raise ValueError("Estado no válido. Debe ser 'activo' o 'inactivo'.")

    producto = buscar_por_id(productos, id_producto)
    if producto is None:
        raise ValueError("No existe un producto con ese ID.")

    servicios = producto.get("servicios", {})
    if nombre_servicio not in servicios:  # Comprueba si existe la clave dentro del dict
        raise ValueError(f"El servicio '{nombre_servicio}' no existe en este producto.")

    # Modificar clave dentro del diccionario anidado
    servicios[nombre_servicio] = nuevo_estado


def anadir_producto(productos, nuevo_id, titulo, categoria, precio, stock):
    """Ejemplo de cómo AÑADIR un diccionario nuevo validando que el ID no se repita."""
    if buscar_por_id(productos, nuevo_id) is not None:
        raise ValueError(f"Ya existe un producto con el ID {nuevo_id}.")
    if precio < 0 or stock < 0:
        raise ValueError("El precio y el stock deben ser mayores o iguales que 0.")
    if titulo.strip() == "":
        raise ValueError("El título no puede estar vacío.")

    nuevo_producto = {
        "id": nuevo_id,
        "title": titulo.strip(),
        "category": categoria.strip().lower(),
        "price": precio,
        "stock": stock,
        "rating": 0.0,
        "tags": [],
        "dimensions": {},
        "servicios": {},
        "reviews": [],
    }
    productos.append(nuevo_producto)  # .append() añade al final de la lista


def eliminar_producto(productos, id_producto):
    """Ejemplo de cómo BORRAR un diccionario de una lista de forma segura."""
    producto = buscar_por_id(productos, id_producto)
    if producto is None:
        raise ValueError(f"No existe ningún producto con ID {id_producto}.")

    # .remove() elimina ese diccionario concreto de la lista
    # (Seguro hacerlo fuera de un 'for'; nunca borres mientras recorres con 'for')
    productos.remove(producto)


# =============================================================================
# [MENU] 10. MENÚ INTERACTIVO COMPLETO (while True, try/except, inputs opcionales)
# =============================================================================
def ejecutar_menu(productos):
    while True:  # Bucle infinito hasta que se ejecute 'break' en la opción 0
        print("\n=========== CENTRO DE CONTROL ===========")
        print("1. Mostrar catálogo")
        print("2. Buscar por título")
        print("3. Filtrar (categoría, precio y stock)")
        print("4. Mostrar estadísticas")
        print("5. Consultar ficha detallada por ID")
        print("6. Mostrar alertas")
        print("7. Actualizar stock de un producto")
        print("8. Ver top 3 más caros")
        print("0. Salir")

        # input() SIEMPRE devuelve texto (str). .strip() evita errores si meten espacios
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            mostrar_productos(productos)

        elif opcion == "2":
            texto = input("Texto a buscar en el título: ")
            encontrados = buscar_por_titulo(productos, texto)
            mostrar_productos(encontrados)

        elif opcion == "3":
            # --- PATRÓN DE INPUTS OPCIONALES (pulsar Enter = desactivar filtro) ---
            cat_texto = input("Categoría (Enter para cualquiera): ").strip()
            if cat_texto == "":
                categoria = None
            else:
                categoria = cat_texto

            precio_texto = input("Precio máximo (Enter para sin límite): ").strip()
            precio_max = None
            precio_valido = True
            if precio_texto != "":
                try:
                    # Usamos float() porque los precios pueden llevar decimales (19.99)
                    precio_max = float(precio_texto)
                except ValueError:
                    print("Error: el precio debe ser un número (usa punto para decimales).")
                    precio_valido = False

            if precio_valido:
                disp_texto = input("¿Solo disponibles? (s/n): ").strip().lower()
                solo_disponibles = (disp_texto == "s")  # True si escribió 's', si no False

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
            # --- PATRÓN DE PEDIR UN ID NUMÉRICO CON try/except ---
            try:
                id_buscado = int(input("Introduce el ID del producto: "))
                encontrado = buscar_por_id(productos, id_buscado)
                if encontrado is None:
                    print("No existe ningún producto con ese ID.")
                else:
                    mostrar_ficha(encontrado)
                    # TRUCO: si quieres pasar 1 solo dict a una función que espera LISTA,
                    # envuélvelo entre corchetes -> mostrar_productos([encontrado])
            except ValueError:
                print("Error: el ID debe ser un número entero.")

        elif opcion == "6":
            umbral_texto = input("Umbral de stock bajo (Enter para 5): ").strip()
            try:
                if umbral_texto == "":
                    umbral = 5
                else:
                    umbral = int(umbral_texto)

                alertas = generar_alertas(productos, umbral=umbral)
                if not alertas:
                    print("No hay alertas activas.")
                else:
                    for alerta in alertas:
                        print(f"[{alerta['tipo']}] {alerta['titulo']}: {alerta['mensaje']}")
            except ValueError as error:
                # Atrapa TANTO un texto mal escrito en int() COMO el raise de umbral < 0
                print(f"Error: {error}")

        elif opcion == "7":
            try:
                id_prod = int(input("ID del producto: "))
                nuevo_stock = int(input("Nuevo stock: "))
                actualizar_stock(productos, id_prod, nuevo_stock)
                print("Stock actualizado correctamente.")
            except ValueError as error:
                # 'as error' guarda el texto del raise ValueError(...) en la variable 'error'
                print(f"Error: {error}")

        elif opcion == "8":
            ordenados = ordenar_productos(productos, campo="price", descendente=True)
            mostrar_productos(ordenados[:3])  # [:3] coge los 3 primeros (no falla si hay menos)

        elif opcion == "0":
            print("Saliendo... Recuerda que los cambios no se guardan al cerrar.")
            break  # Única forma de salir del while True

        else:
            print("Opción desconocida. Elige un número del 0 al 8.")


# PUNTO DE ARRANQUE ESTÁNDAR (solo ejecuta el menú si lanzas este archivo directamente)
if __name__ == "__main__":
    ejecutar_menu(PRODUCTOS)


# =============================================================================
# [TRAMPAS] 11. LAS 12 TRAMPAS TÍPICAS DE EXAMEN (REVISAR ANTES DE ENTREGAR)
# =============================================================================
# 1. LISTA VACÍA []:
#    El corrector probará tus funciones pasándoles []. Si haces lista[0] o
#    divides entre len(lista) sin poner 'if not lista:' al principio, suspende esa prueba.
#
# 2. CLAVES QUE FALTAN EN ALGÚN DICCIONARIO:
#    Si un producto no tiene "tags", "dimensions" o "depth", hacer p["tags"]
#    explota con KeyError. Usa siempre p.get("tags", []) o p.get("dimensions", {}).
#
# 3. NO IMPRIMIR CUANDO PIDEN DEVOLVER (print vs return):
#    Si el enunciado dice "devuelve una lista / diccionario y no imprime nada",
#    prohibido poner print() dentro de esa función. Usa solo 'return'.
#    Si imprimes sin hacer 'return', tu función devuelve None y fallan los tests.
#
# 4. USAR LA VARIABLE GLOBAL DENTRO DE UNA FUNCIÓN:
#    Nunca escribas PRODUCTOS (mayúscula) dentro de un 'def'. Usa siempre el
#    parámetro que recibe la función (productos en minúscula). Si no, cuando el
#    profesor pruebe tu función con OTRA lista distinta, leerá la lista equivocada.
#
# 5. MODIFICAR LA LISTA ORIGINAL SIN QUERER:
#    Al filtrar u ordenar, crea siempre una lista nueva (resultado = [] o sorted()).
#    Nunca uses .sort() ni .remove() sobre la lista recibida si piden no alterarla.
#
# 6. SINGULAR vs PLURAL (Diccionario vs Lista de diccionarios):
#    - Si el parámetro es 'producto' (1 dict): accedes directo -> producto["title"].
#    - Si el parámetro es 'productos' (lista): necesitas un 'for p in productos:'.
#    - Si tienes 1 dict y quieres pasarlo a una función que espera una lista: [producto].
#
# 7. MAYÚSCULAS, MINÚSCULAS Y ESPACIOS:
#    Al buscar o filtrar texto del usuario, normaliza SIEMPRE ambos lados con
#    .strip().lower(). Y recuerda: 'in' busca coincidencia parcial, '==' exacta.
#
# 8. if / elif (EXCLUYENTE) vs if / if (ACUMULATIVO):
#    Si dos condiciones pueden cumplirse a la vez en el mismo producto (ej: stock
#    bajo Y valoración baja), tienen que ir en dos 'if' separados. Si son
#    excluyentes (agotado vs stock bajo), van con 'if / elif'.
#
# 9. CLAVES PARECIDAS CON DISTINTO SIGNIFICADO:
#    Lee bien el enunciado: producto["rating"] NO es lo mismo que la media de
#    resena["rating"] dentro de producto["reviews"].
#
# 10. round(x, 2) vs f"{x:.2f}":
#     - En un return numérico o diccionario: usa round(valor, 2).
#     - Solo para mostrar bonito en un print: usa f"{valor:.2f}".
#
# 11. input() SIEMPRE DEVUELVE TEXTO (str):
#     - En el menú compara con comillas: if opcion == "1":
#     - Para IDs o cantidades: int(input(...)) dentro de try / except ValueError.
#     - Para precios o notas con decimales: float(input(...)) dentro de try / except.
#
# 12. DECIMALES EN ESPAÑA:
#     En Python los decimales van con PUNTO (9.99), nunca con coma (9,99).
#     (Truco extra si el usuario mete coma: float(texto.replace(",", "."))).


# =============================================================================
# [ERRORES] 12. TRADUCTOR RÁPIDO DE ERRORES EN CONSOLA
# =============================================================================
# UnboundLocalError              -> Hiciste suma += x sin crear 'suma = 0' antes del for.
# TypeError: list indices... str -> Hiciste lista['clave'] sobre una LISTA (falta un for).
# TypeError: 'NoneType' is not.. -> Intentaste leer algo de una variable que vale None
#                                   (ej: buscar_por_id devolvió None o olvidaste 'return').
# KeyError: 'algo'               -> La clave no existe (revisa tildes/mayúsculas o usa .get()).
# IndexError: list index out...  -> Hiciste lista[0] sobre una lista vacía [].
# ZeroDivisionError              -> Dividiste entre len(lista) cuando la lista estaba vacía.
# ValueError: too many values... -> Pusiste 'for k, v in dic:' y te faltó '.items()'.
# ValueError: invalid literal... -> Metieron letras en un int(input()) fuera de try/except.
# IndentationError               -> Espacios/tabuladores mal alineados en un if/for/def.
# SyntaxError                    -> Faltan dos puntos ':' al final de def/if/for,
#                                   falta cerrar un paréntesis/comilla, o pusiste '=' en un if.