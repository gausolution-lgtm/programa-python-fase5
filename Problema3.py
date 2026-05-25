# ============================================
# PROBLEMA 3 - AUDITORÍA DE INVENTARIO
# GAUDEINER GAMEZ
# Curso: Fundamentos de Programación
# Código: 213022B_2201
# ============================================

# Matriz de inventario
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    ["A101", "Teclado", 5, 10],
    ["A102", "Mouse", 15, 10],
    ["A103", "Monitor", 3, 5],
    ["A104", "Memoria USB", 20, 15],
    ["A105", "Impresora", 1, 4]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Título del reporte
print("===================================")
print("   LISTA DE PEDIDOS DE INVENTARIO")
print("===================================\n")


# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamado de la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock Actual:", stock_actual)
    print("Stock Mínimo:", stock_minimo)
    print("Cantidad a Pedir:", cantidad_pedir)
    print("-----------------------------------")