# Fundamentos de Programación - 213022
# Fase 5 - Evaluación Final POA - Problema 2
# Estudiante: Richard Gauthier - Grupo 213022_55
# Promoción en el menú de un restaurante

# Valores definidos previamente para la promoción
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 25000
PORCENTAJE_DESCUENTO = 15

# Matriz del menú: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Bandeja paisa", "Plato fuerte", 32000],
    ["Ajiaco santafereño", "Plato fuerte", 28000],
    ["Sancocho de gallina", "Plato fuerte", 25000],
    ["Arroz con pollo", "Plato fuerte", 22000],
    ["Picada para compartir", "Entrada", 35000],
    ["Empanadas (3 unidades)", "Entrada", 9000],
    ["Limonada de coco", "Bebida", 8500],
    ["Postre de natas", "Postre", 7500],
]


def calcular_precio_final(categoria, precio_base):
    # Aplica el descuento solo si se cumplen las dos condiciones
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


def mostrar_menu(matriz):
    print("=" * 66)
    print("MENÚ DEL RESTAURANTE - PROMOCIÓN")
    print("Categoría objetivo:", CATEGORIA_OBJETIVO)
    print(f"Umbral de precio: ${UMBRAL_PRECIO:,}")
    print("Descuento:", PORCENTAJE_DESCUENTO, "%")
    print("=" * 66)
    print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>14}  Promoción")
    print("-" * 66)

    productos_con_promocion = 0
    for producto in matriz:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            promocion = "Sí"
            productos_con_promocion = productos_con_promocion + 1
        else:
            promocion = "No"

        print(f"{nombre:<24}{precio_base:>14,.0f}{precio_final:>14,.0f}  {promocion}")

    print("-" * 66)
    print("Total de productos en el menú:", len(matriz))
    print("Productos con promoción:", productos_con_promocion)


mostrar_menu(menu)
