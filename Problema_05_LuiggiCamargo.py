# ---------------------------------------------------------------
# Nombre del estudiante: Luiggi Andres Camargo Aragon
# Grupo: 213022_1127
# Programa: Ingenieria de Sistemas
# Curso: Fundamentos de Programacion - Fase 5 Evaluacion Final POA
# Problema 5 - Horas trabajadas por un equipo durante la semana
# Autor: Luiggi Andres Camargo Aragon
# ---------------------------------------------------------------

# Matriz de horas trabajadas por el equipo.
# Formato de cada fila:
# [Nombre del recurso, Lunes, Martes, Miercoles, Jueves, Viernes]
horas_equipo = [
    ["Ana", 8, 9, 8, 10, 9],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Marta", 7, 6, 8, 7, 5],
    ["Jorge", 10, 9, 9, 8, 7]
]

# Limite de horas semanales para el horario estandar
LIMITE_HORAS = 40

dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]


def calcular_jornada(fila):
    """Suma las horas de lunes a viernes de un recurso y clasifica
    su jornada laboral.

    Parametro: fila -> lista [nombre, lunes, martes, miercoles, jueves, viernes]
    Retorna: el total de horas y la clasificacion de la jornada.
    """
    total = 0
    # Se empieza en la posicion 1 porque la posicion 0 es el nombre
    for i in range(1, len(fila)):
        total = total + fila[i]

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


def mostrar_matriz(matriz):
    """Muestra la matriz de horas en forma de tabla."""
    print("Recurso".ljust(10), end="")
    for dia in dias:
        print(dia[:3].ljust(6), end="")
    print()
    for fila in matriz:
        print(fila[0].ljust(10), end="")
        for i in range(1, len(fila)):
            print(str(fila[i]).ljust(6), end="")
        print()


# ---------------- Programa principal ----------------
print("=== HORAS TRABAJADAS POR EL EQUIPO ===")
mostrar_matriz(horas_equipo)

print("\n=== INFORME DE JORNADA SEMANAL ===")
print("Recurso".ljust(10) + "Total horas".ljust(14) + "Clasificacion")

contador_sobretiempo = 0
for fila in horas_equipo:
    total, clasificacion = calcular_jornada(fila)
    print(fila[0].ljust(10) + str(total).ljust(14) + clasificacion)
    if clasificacion == "Sobretiempo":
        contador_sobretiempo = contador_sobretiempo + 1

print(f"\nRecursos con sobretiempo: {contador_sobretiempo} de {len(horas_equipo)}")

# Pausa para que la ventana no se cierre antes de leer los resultados
input("\nPresione Enter para salir...")
