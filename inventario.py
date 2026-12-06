
# Matriz de inventario
inventario = [
    [101, "Cuadernos", 8, 20],
    [102, "Lapiceros", 35, 15],
    [103, "Carpetas", 5, 12],
    [104, "Borradores", 10, 10],
    [105, "Marcadores", 3, 18]
]

# Función para calcular la cantidad que se debe solicitar
def calcular_cantidad(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Recorrer los artículos y mostrar los resultados
print("===== REPORTE DE INVENTARIO =====")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad(stock_actual, stock_minimo)

    print("--------------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Cantidad a solicitar:", cantidad, "unidades")

print("--------------------------------")
print("Fin del reporte de inventario")
