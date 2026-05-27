matriculados = {"Ana", "Hugo", "Lucas", "Sara"}
asistentes = {"Ana", "Lucas"}
# Diferencia de conjuntos (Matriculados MENOS Asistentes)
ausentes = matriculados.difference(asistentes)
print(f"Estudiantes ausentes en la sesión: {ausentes}")