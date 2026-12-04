"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 2: Promoción en menú de restaurante mediante matriz.
"""
def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str,
    umbral_precio: float,
    descuento: float = 0.15,
) -> float:
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base
    return round(precio_final, 2)
def procesar_menu(
    menu: list[list],
    categoria_objetivo: str,
    umbral_precio: float,
    descuento: float = 0.15,
) -> list[dict]:
    resultados = []
    for producto in menu:
        nombre, categoria, precio_base = producto[0], producto[1], float(producto[2])
        precio_final = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
            descuento=descuento,
        )
        aplica_promo = precio_final < precio_base
        resultados.append(
            {
                "nombre": nombre,
                "categoria": categoria,
                "precio_base": precio_base,
                "precio_final": precio_final,
                "aplica_promo": aplica_promo,
            }
        )
    return resultados
def mostrar_reporte(
    resultados: list[dict],
    categoria_objetivo: str,
    umbral_precio: float,
) -> None:
    print("=" * 72)
    print("REPORTE DE PROMOCIONES - MENÚ DEL RESTAURANTE")
    print(f"Categoría objetivo: {categoria_objetivo} | Umbral precio base: > ${umbral_precio:,.2f}")
    print("=" * 72)
    for item in resultados:
        estado = "PROMO 15% APLICADA" if item["aplica_promo"] else "PRECIO BASE MANTENIDO"
        print(
            f"Producto: {item['nombre']:<26} | "
            f"Base: ${item['precio_base']:>9,.2f} | "
            f"Final: ${item['precio_final']:>9,.2f} | "
            f"{estado}"
        )
    print("=" * 72)
def main() -> None:
    menu_restaurante = [
        ["Lomo a la plancha", "Platos fuertes", 38000],
        ["Pechuga gratinada", "Platos fuertes", 24000],
        ["Limonada de coco", "Bebidas", 12000],
        ["Tiramisú casero", "Postres", 16500],
        ["Ensalada César", "Entradas", 19000],
        ["Combo hamburguesa doble", "Combos", 32000],
    ]
    categoria_objetivo = "Platos fuertes"
    umbral_precio = 25000.0
    reporte = procesar_menu(
        menu=menu_restaurante,
        categoria_objetivo=categoria_objetivo,
        umbral_precio=umbral_precio,
        descuento=0.15,
    )
    mostrar_reporte(reporte, categoria_objetivo, umbral_precio)
if __name__ == "__main__":
    main()
