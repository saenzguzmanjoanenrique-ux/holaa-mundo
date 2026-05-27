laboratorio = set()
# Agregar elementos
laboratorio.add("Carlos")
laboratorio.add("Ana")
# Eliminar de forma segura con discard (no genera error si el elemento no
#existe
laboratorio.discard("Pedro")
print(f"Estudiantes actuales en el laboratorio: {laboratorio}")