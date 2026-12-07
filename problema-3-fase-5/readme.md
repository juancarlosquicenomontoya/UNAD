# Fase 5 - Evaluación Final POA: Control de Reabastecimiento de Inventario (Problema 3)

Solución desarrollada en **Python** para la actividad **Fase 5 - Evaluación Final POA** del curso **Fundamentos de Programación (Código 213022)** de la **Universidad Nacional Abierta y a Distancia (UNAD)**.

## Información del estudiante

- **Estudiante:** Juan Carlos Quiceno Montoya
- **Código:** 2204
- **Grupo:** 213022A_2204
- **Programa académico:** Ingeniería en Inteligencia Artificial y Ciencia de Datos
- **Curso:** Fundamentos de Programación (213022)
- **Tutor:** Haddy Moreno A.

## Descripción del Problema 3

Se dispone de una matriz que almacena información de inventario con el siguiente formato por fila:

```python
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
```

La herramienta determina qué artículos requieren reabastecimiento y calcula la cantidad exacta a solicitar aplicando la siguiente lógica de negocio:

- Si `stock_actual < stock_minimo`: la cantidad a pedir es `stock_minimo - stock_actual`.
- Si `stock_actual >= stock_minimo`: la cantidad a pedir es `0`.

## Estructura del proyecto

```text
.
├── reabastecimiento_inventario.py   # Código fuente principal en Python
├── README.md                        # Documentación del repositorio
└── .gitignore                       # Exclusión de archivos temporales de Python
```

## Diseño modular y estructuras aplicadas

- **Estructuras secuenciales y de control (`if / elif / else`):**
  - Validación de reglas de reabastecimiento en `calcular_cantidad_a_pedir()`.
  - Clasificación del estado del stock en `evaluar_estado_stock()`.
  - Validación de datos de entrada y manejo de opciones del menú.
- **Estructuras de repetición (`for` y `while`):**
  - Ciclos `for` para recorrer la matriz de inventario, generar el informe y buscar artículos por código.
  - Ciclos `while` para validar entradas numéricas/texto y mantener activo el menú interactivo.
- **Funciones:**
  - `crear_inventario_inicial()`: inicializa la matriz con 6 artículos que cubren todos los escenarios (`stock < mínimo`, `stock == mínimo`, `stock > mínimo` y `stock == 0`).
  - `calcular_cantidad_a_pedir(stock_actual, stock_minimo)`: calcula la cantidad exacta a pedir.
  - `evaluar_estado_stock(cantidad_a_pedir)`: clasifica el artículo como `"Requiere pedido"` o `"Stock suficiente"`.
  - `generar_reporte_reabastecimiento(inventario)`: procesa la matriz y calcula estadísticas generales.
  - `mostrar_informe_reabastecimiento(inventario)`: presenta la tabla y la lista final de artículos con la cantidad exacta a solicitar.
  - `buscar_articulo_por_codigo(inventario, codigo_buscado)`: consulta un artículo específico.
  - `agregar_articulo(inventario)`: permite registrar nuevos artículos en la matriz.
  - `ejecutar_menu(inventario)` y `main()`: orquestan la ejecución del programa.

## Cómo ejecutar el programa

Requisitos: **Python 3.8 o superior** (no requiere librerías externas).

```bash
python reabastecimiento_inventario.py
```

## Ejemplo de salida esperada

```text
======================================================================================
INFORME DE REABASTECIMIENTO DE INVENTARIO
======================================================================================
Código     Nombre del artículo            Actual   Mínimo   A pedir  Estado
--------------------------------------------------------------------------------------
ART-001    Teclado mecánico USB                4       10         6  Requiere pedido
ART-002    Mouse inalámbrico óptico           15       12         0  Stock suficiente
ART-003    Monitor LED 24 pulgadas             5        5         0  Stock suficiente
ART-004    Cable HDMI 2 metros                 0       20        20  Requiere pedido
ART-005    Memoria USB 64 GB                   8       15         7  Requiere pedido
ART-006    Audífonos con micrófono            11        8         0  Stock suficiente
--------------------------------------------------------------------------------------

LISTA DE SOLICITUD DE REABASTECIMIENTO (Artículo -> Cantidad exacta a pedir):
  - Teclado mecánico USB: 6 unidades
  - Mouse inalámbrico óptico: 0 unidades
  - Monitor LED 24 pulgadas: 0 unidades
  - Cable HDMI 2 metros: 20 unidades
  - Memoria USB 64 GB: 7 unidades
  - Audífonos con micrófono: 0 unidades

RESUMEN GENERAL:
  * Total de artículos registrados     : 6
  * Artículos que requieren pedido     : 3
  * Total de unidades por solicitar    : 33
======================================================================================
```
