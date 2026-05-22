# Matriz de artículos
articulos = [
    ["A001", "Mouse", 5, 10],
    ["A002", "Teclado", 12, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "USB", 20, 15],
    ["A005", "Audifonos", 2, 6]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    else:
        return 0

# Título
print("LISTA DE PEDIDOS")
print("---------------------------")

# Recorrer la matriz
for articulo in articulos:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("---------------------------")