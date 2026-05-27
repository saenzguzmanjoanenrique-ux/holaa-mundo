colores = ("Rojo", "Verde")
# Paso 1: Convertir a lista
lista_temporal = list(colores)
# Paso 2: Modificar el elemento en la lista
lista_temporal[0] = "Azul"
# Paso 3: Convertir de vuelta a tupla
colores = tuple(lista_temporal)
print(f"Tupla final modificada: {colores}")