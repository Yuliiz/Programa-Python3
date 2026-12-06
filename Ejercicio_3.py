# EJERCICIO 3

# Se dispone de una matriz que contiene información de inventario, con el siguiente formato:

# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

# Se requiere desarrollar una herramienta que determine qué artículos necesitan ser reabastecidos.

# Requisitos de desarrollo

# • Matriz: Crear una matriz con al menos 5 artículos.
# • Módulos: Implementar una función que determine la cantidad exacta a pedir para cada artículo. [ok]
# • Lógica de negocio: o Si el stock actual es menor que el stock mínimo requerido, [ok]
# la cantidad a pedir será: o Stock mínimo requerido − Stock actual 
# o Si el stock actual es mayor o igual al stock mínimo, la
# cantidad a pedir será cero. 

# • Salida:
# Mostrar una lista con el nombre de cada artículo y la cantidad
# exacta que debe ser solicitada.

# Matriz [codigo, Nombre, stock actual, stock minimo]
inventario = [
    ["01","Cuaderno",3,10],
    ["02","Lapiz",25,15],
    ["03","Borrador",8,8],
    ["04","Carpeta",4,9],
    ["05","Resaltador",12,6],
]

# Funcion principal
def calcularCantidad_a_Pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def imprimir_informe (matriz):
    print(" <<<< Reporte de Reabastecimiento de Inventario >>>>")
    print("-" * 60)
    for articulo in matriz:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcularCantidad_a_Pedir(stock_actual, stock_minimo)

        print(f"{nombre}: {cantidad} unidades")

imprimir_informe(inventario)