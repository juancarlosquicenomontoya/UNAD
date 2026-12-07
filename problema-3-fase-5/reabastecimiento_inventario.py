"""
Universidad Nacional Abierta y a Distancia (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
Curso: Fundamentos de Programación (213022)
Grupo: 213022A_2204
Fase 5 - Evaluación Final POA

Estudiante: Juan Carlos Quiceno Montoya
Tutor: Haddy Moreno A.

Problema 3 - Control de Reabastecimiento de Inventario:
Gestiona una matriz de inventario con formato:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
y determina la cantidad exacta que debe solicitarse para cada artículo.
"""


def crear_inventario_inicial():
    """
    Crea y retorna la matriz inicial de inventario con 6 artículos.
    Formato de cada fila:
    [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    """
    inventario = [
        ["ART-001", "Teclado mecánico USB", 4, 10],
        ["ART-002", "Mouse inalámbrico óptico", 15, 12],
        ["ART-003", "Monitor LED 24 pulgadas", 5, 5],
        ["ART-004", "Cable HDMI 2 metros", 0, 20],
        ["ART-005", "Memoria USB 64 GB", 8, 15],
        ["ART-006", "Audífonos con micrófono", 11, 8],
    ]
    return inventario


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.

    Lógica de negocio:
    - Si el stock actual es menor que el stock mínimo requerido:
      cantidad = stock_minimo - stock_actual
    - Si el stock actual es mayor o igual al stock mínimo requerido:
      cantidad = 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def evaluar_estado_stock(cantidad_a_pedir):
    """Retorna una etiqueta descriptiva del estado de reabastecimiento."""
    if cantidad_a_pedir > 0:
        return "Requiere pedido"
    else:
        return "Stock suficiente"


def generar_reporte_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario utilizando una estructura repetitiva (for)
    y calcula la cantidad exacta a solicitar para cada artículo.

    Retorna:
    - resultados: lista de diccionarios con el detalle calculado por artículo.
    - articulos_a_reabastecer: cantidad de artículos que requieren pedido.
    - total_unidades_pedir: suma total de unidades a solicitar.
    """
    resultados = []
    articulos_a_reabastecer = 0
    total_unidades_pedir = 0

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        estado = evaluar_estado_stock(cantidad_pedir)

        if cantidad_pedir > 0:
            articulos_a_reabastecer += 1
            total_unidades_pedir += cantidad_pedir

        resultados.append({
            "codigo": codigo,
            "nombre": nombre,
            "stock_actual": stock_actual,
            "stock_minimo": stock_minimo,
            "cantidad_pedir": cantidad_pedir,
            "estado": estado,
        })

    return resultados, articulos_a_reabastecer, total_unidades_pedir


def mostrar_informe_reabastecimiento(inventario):
    """
    Imprime el informe detallado de inventario y la lista con el nombre de cada
    artículo junto a la cantidad exacta que debe ser solicitada.
    """
    resultados, articulos_a_reabastecer, total_unidades = (
        generar_reporte_reabastecimiento(inventario)
    )

    print("\n" + "=" * 86)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 86)
    print(
        f"{'Código':<10} {'Nombre del artículo':<28} {'Actual':>8} "
        f"{'Mínimo':>8} {'A pedir':>9}  {'Estado'}"
    )
    print("-" * 86)

    for item in resultados:
        print(
            f"{item['codigo']:<10} {item['nombre']:<28} "
            f"{item['stock_actual']:>8} {item['stock_minimo']:>8} "
            f"{item['cantidad_pedir']:>9}  {item['estado']}"
        )

    print("-" * 86)
    print("\nLISTA DE SOLICITUD DE REABASTECIMIENTO (Artículo -> Cantidad exacta a pedir):")
    for item in resultados:
        print(f"  - {item['nombre']}: {item['cantidad_pedir']} unidades")

    print("\nRESUMEN GENERAL:")
    print(f"  * Total de artículos registrados     : {len(resultados)}")
    print(f"  * Artículos que requieren pedido     : {articulos_a_reabastecer}")
    print(f"  * Total de unidades por solicitar    : {total_unidades}")
    print("=" * 86)


def buscar_articulo_por_codigo(inventario, codigo_buscado):
    """Busca un artículo en la matriz según su código (insensible a mayúsculas)."""
    codigo_normalizado = codigo_buscado.strip().upper()
    for articulo in inventario:
        if articulo[0].upper() == codigo_normalizado:
            return articulo
    return None


def leer_entero_no_negativo(mensaje):
    """
    Solicita un número entero mayor o igual a cero usando un ciclo while
    para garantizar una entrada válida.
    """
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
            if valor < 0:
                print("Error: el valor debe ser un número entero mayor o igual a 0.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def agregar_articulo(inventario):
    """Permite agregar un nuevo artículo a la matriz de inventario con validaciones."""
    print("\n--- AGREGAR NUEVO ARTÍCULO AL INVENTARIO ---")

    while True:
        codigo = input("Ingrese el código del artículo (ej. ART-007): ").strip().upper()
        if not codigo:
            print("Error: el código no puede estar vacío.")
        elif buscar_articulo_por_codigo(inventario, codigo) is not None:
            print(f"Error: ya existe un artículo con el código '{codigo}'.")
        else:
            break

    while True:
        nombre = input("Ingrese el nombre del artículo: ").strip()
        if not nombre:
            print("Error: el nombre no puede estar vacío.")
        else:
            break

    stock_actual = leer_entero_no_negativo("Ingrese el stock actual: ")
    stock_minimo = leer_entero_no_negativo("Ingrese el stock mínimo requerido: ")

    inventario.append([codigo, nombre, stock_actual, stock_minimo])
    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print(
        f"\nArtículo '{nombre}' ({codigo}) agregado correctamente. "
        f"Cantidad a pedir: {cantidad_pedir} unidades."
    )


def consultar_articulo(inventario):
    """Permite consultar un artículo específico por código y ver su cantidad a pedir."""
    print("\n--- CONSULTAR ARTÍCULO POR CÓDIGO ---")
    codigo = input("Ingrese el código del artículo a consultar (ej. ART-001): ").strip()
    articulo = buscar_articulo_por_codigo(inventario, codigo)

    if articulo is None:
        print(f"No se encontró ningún artículo con el código '{codigo}'.")
    else:
        cantidad_pedir = calcular_cantidad_a_pedir(articulo[2], articulo[3])
        estado = evaluar_estado_stock(cantidad_pedir)
        print(f"\n  Código          : {articulo[0]}")
        print(f"  Nombre          : {articulo[1]}")
        print(f"  Stock actual    : {articulo[2]}")
        print(f"  Stock mínimo    : {articulo[3]}")
        print(f"  Cantidad a pedir: {cantidad_pedir} unidades")
        print(f"  Estado          : {estado}")


def ejecutar_menu(inventario):
    """
    Menú interactivo implementado con estructura repetitiva while y
    estructura condicional if/elif/else.
    """
    continuar = True
    while continuar:
        print("\nMENÚ DE OPCIONES")
        print("  1. Ver informe completo de reabastecimiento")
        print("  2. Consultar un artículo por código")
        print("  3. Agregar un nuevo artículo al inventario")
        print("  4. Salir")

        try:
            opcion = input("Seleccione una opción (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nFinalizando programa...")
            break

        if opcion == "1":
            mostrar_informe_reabastecimiento(inventario)
        elif opcion == "2":
            consultar_articulo(inventario)
        elif opcion == "3":
            agregar_articulo(inventario)
        elif opcion == "4":
            print("\nGracias por utilizar el sistema de reabastecimiento de inventario.")
            continuar = False
        else:
            print("Opción no válida. Por favor seleccione un número entre 1 y 4.")


def main():
    """Función principal que coordina la ejecución secuencial del programa."""
    print("=" * 86)
    print("UNAD - FUNDAMENTOS DE PROGRAMACIÓN (213022) - FASE 5: EVALUACIÓN FINAL POA")
    print("Estudiante: Juan Carlos Quiceno Montoya | Grupo: 213022A_2204")
    print("Problema 3: Herramienta de Reabastecimiento de Inventario")
    print("=" * 86)

    inventario = crear_inventario_inicial()
    mostrar_informe_reabastecimiento(inventario)
    ejecutar_menu(inventario)


if __name__ == "__main__":
    main()
