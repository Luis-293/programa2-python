productos = [
    ["Hamburguesa", "Principal", 25000.00],
    ["Ensalada César", "Acompañamiento", 12500.00],
    ["Pizza Margarita", "Principal", 28000.00],
    ["Limonada", "Bebida", 8000.00],
    ["Tiramisú", "Postre", 15000.00],
    ["Café Expreso", "Bebida", 6500.00],
]

def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral, descuento=0.15):
    """Calcula el precio final aplicando promoción cuando corresponde."""
    if categoria_producto == categoria_objetivo and precio_base > umbral:
        return round(precio_base * (1 - descuento), 2)
    return precio_base


def generar_informe_precios(productos_data, categoria_objetivo, umbral):
    """Genera un informe del precio base y precio final para cada producto."""
    informe = []
    for nombre, categoria, precio_base in productos_data:
        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral)
        informe.append((nombre, categoria, precio_base, precio_final))
    return informe


def imprimir_informe_precios(informe):
    """Imprime el informe de precios y promociones."""
    print("Informe de precios con la promoción aplicada")
    print("Producto          | Categoría     | Precio Base   | Precio Final")
    print("------------------|---------------|---------------|--------------")
    for nombre, categoria, precio_base, precio_final in informe:
        print(f"{nombre:<18} | {categoria:<13} | ${precio_base:>12,.2f} | ${precio_final:>12,.2f}")


if __name__ == "__main__":
    categoria_objetivo = "Principal"
    umbral_precio = 20000.00
    informe = generar_informe_precios(productos, categoria_objetivo, umbral_precio)
    imprimir_informe_precios(informe)
