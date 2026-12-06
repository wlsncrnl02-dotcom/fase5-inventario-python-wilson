# Fase 5 - Fundamentos de Programacion
# Problema 3: Control de inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reabastecimiento(inventario):
    print("\nINFORME DE REABASTECIMIENTO")
    print("-" * 55)
    print("{:<12} {:<22} {:>10}".format(
        "Codigo", "Articulo", "Cantidad"))

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(
            stock_actual, stock_minimo)

        print("{:<12} {:<22} {:>10}".format(
            codigo, nombre, cantidad))


inventario = [
    ["A001", "Cuadernos", 12, 20],
    ["A002", "Lapiceros", 35, 25],
    ["A003", "Carpetas", 8, 15],
    ["A004", "Resmas de papel", 10, 10],
    ["A005", "Marcadores", 4, 12]
]

mostrar_reabastecimiento(inventario)

