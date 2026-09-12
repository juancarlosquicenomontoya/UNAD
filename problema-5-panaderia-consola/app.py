# =========================================================
# Nombre del estudiante: [Tu Nombre Completo]
# Grupo: [Número de tu grupo, ej. 213022_123]
# Programa: Ingeniería en IA y Ciencia de Datos
# Código Fuente: autoría propia
# Fase 2 - Variables, constantes y Estructuras de control
# Problema seleccionado: Problema 5
# =========================================================

# --- DECLARACIÓN DE CONSTANTES ---
# Precios de los panes
PRECIO_INTEGRAL = 2000     # Precio unitario pan integral
PRECIO_FRANCES = 3000      # Precio unitario pan francés
PRECIO_QUESO = 1000        # Precio unitario pan de queso

# Precios de los pasteles
PRECIO_CHOCOLATE = 6000    # Precio unitario pastel de chocolate
PRECIO_MANZANA = 5000      # Precio unitario pastel de manzana

# Configuración de descuentos
UMBRAL_DESCUENTO = 10000   # Monto mínimo para aplicar descuento
PORCENTAJE_DESCUENTO = 0.20 # 20% de descuento


# ==========================================
# FUNCIÓN AUXILIAR (Control de errores)
# ==========================================
def solicitar_cantidad(nombre_producto, precio):
    """
    Usa una estructura de control 'while' para asegurar que el usuario
    ingrese un número entero válido y no negativo.
    """
    while True:
        try:
            entrada = input(f"-> {nombre_producto} (${precio:,}): ")
            # Si el usuario no escribe nada, asumimos que quiere 0
            if entrada.strip() == "":
                return 0
            
            cantidad = int(entrada)
            if cantidad >= 0:
                return cantidad
            else:
                print("Por favor, ingrese un número mayor o igual a cero.")
        except ValueError:
            print("Entrada inválida. Ingrese un número entero o presione Enter para 0.")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================
def main():
    print("=============================================")
    print("        BIENVENIDO A LA PANADERÍA UNAD       ")
    print("=============================================")
    print("MATERIA FUNDAMENTOS DE PROGRAMACIÓN")
    print("INGENIERA EN IA Y CIENCIA DE DATOS")
    print("SEMESTRE 1")
    print("FASE 2 - VARIABLES, CONSTANTES Y ESTRUCTURAS DE CONTROL")
    print("=============================================")
    print("A continuación se muestra nuestro menú.")
    print("Por favor, ingrese la cantidad que desea llevar de cada producto.")
    print("(Presione Enter sin escribir nada para omitir un producto)\n")

    # --- CAPTURA DE DATOS (ENTRADAS) ---
    print("--- SECCIÓN DE PANES ---")
    cant_integral = solicitar_cantidad("Pan Integral", PRECIO_INTEGRAL)
    cant_frances = solicitar_cantidad("Pan Francés", PRECIO_FRANCES)
    cant_queso = solicitar_cantidad("Pan de Queso", PRECIO_QUESO)

    print("\n--- SECCIÓN DE PASTELES ---")
    cant_chocolate = solicitar_cantidad("Pastel de Chocolate", PRECIO_CHOCOLATE)
    cant_manzana = solicitar_cantidad("Pastel de Manzana", PRECIO_MANZANA)

    # --- CÁLCULO DEL SUBTOTAL ---
    subtotal = (
        (cant_integral * PRECIO_INTEGRAL) +
        (cant_frances * PRECIO_FRANCES) +
        (cant_queso * PRECIO_QUESO) +
        (cant_chocolate * PRECIO_CHOCOLATE) +
        (cant_manzana * PRECIO_MANZANA)
    )

    descuento = 0.0

    # --- ESTRUCTURA DE DECISIÓN (EVALUACIÓN DE DESCUENTO) ---
    # Si el subtotal supera los $10.000, se aplica el 20% de descuento
    if subtotal > UMBRAL_DESCUENTO:
        descuento = subtotal * PORCENTAJE_DESCUENTO
    else:
        descuento = 0
    
    total_final = subtotal - descuento

    # --- SALIDA Y MOSTRADO DE RESULTADOS ---
    print("\n=============================================")
    print("             RESUMEN DE SU COMPRA            ")
    print("=============================================")
    
    # Mostrar detalle solo de lo que compró
    if cant_integral > 0: print(f"- {cant_integral}x Pan Integral: ${cant_integral * PRECIO_INTEGRAL:,}")
    if cant_frances > 0: print(f"- {cant_frances}x Pan Francés: ${cant_frances * PRECIO_FRANCES:,}")
    if cant_queso > 0: print(f"- {cant_queso}x Pan de Queso: ${cant_queso * PRECIO_QUESO:,}")
    if cant_chocolate > 0: print(f"- {cant_chocolate}x Pastel de Chocolate: ${cant_chocolate * PRECIO_CHOCOLATE:,}")
    if cant_manzana > 0: print(f"- {cant_manzana}x Pastel de Manzana: ${cant_manzana * PRECIO_MANZANA:,}")
    
    print("-" * 45)
    print(f"Subtotal:               ${subtotal:,}")
    
    if descuento > 0:
        print(f"Descuento (20%):       -${int(descuento):,}")
    else:
        print("Descuento (20%):        $0 (No supera los $10.000)")
        
    print(f"TOTAL A PAGAR:          ${int(total_final):,}")
    print("=============================================")
    print("          ¡Gracias por su compra!            ")
    print("=============================================")

if __name__ == "__main__":
    main()
