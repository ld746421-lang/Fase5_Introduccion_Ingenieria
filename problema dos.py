
# Leonardo David Gnecco Illidge
# Grupo: 213022_176
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código fuente: autoría propia
# Fase 5 - Evaluación Final POA
# Problema 2: Promociones en un restaurante

# Constantes del programa
DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 20000

# Matriz de productos del restaurante
productos = [
    ["Hamburguesa especial", "Platos fuertes", 28000],
    ["Pizza familiar", "Platos fuertes", 35000],
    ["Ensalada César", "Entradas", 18000],
    ["Jugo natural", "Bebidas", 8000],
    ["Pasta Alfredo", "Platos fuertes", 24000],
    ["Postre de chocolate", "Postres", 12000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# Función para mostrar el informe de promociones
def mostrar_informe():

    print("\n====== PROMOCIONES DEL RESTAURANTE ======")
    print("Categoría objetivo:", CATEGORIA_OBJETIVO)
    print("Descuento:", DESCUENTO * 100, "%")
    print("Umbral de precio: $", UMBRAL_PRECIO)
    print("------------------------------------------")

    for producto in productos:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base
        )

        print("\nProducto:", nombre)
        print("Categoría:", categoria)
        print("Precio base: $", format(precio_base, ","))
        print("Precio final: $", format(precio_final, ",").replace(",", "."))

        if precio_final < precio_base:
            print("Promoción aplicada: 15 % de descuento")
        else:
            print("Promoción aplicada: No")


# Programa principal
mostrar_informe()
