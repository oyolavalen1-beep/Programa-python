# Nombre del estudiante: Valentina Murillo Oyola
# Grupo: 2204
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Código Fuente: autoría propia
#
# Fase 5 - Evaluación Final POA - Problema 5
# Programa que calcula el total de horas semanales trabajadas por cada
# recurso de un equipo y clasifica su jornada laboral.

# Constante: límite de horas para un horario estándar
LIMITE_HORAS = 40

# Arreglo con los nombres de los días (encabezado de la matriz)
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# Matriz con 4 recursos.
# Formato de cada fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Ana Gómez", 8, 9, 8, 10, 9],
    ["Carlos Ruiz", 8, 8, 8, 8, 8],
    ["Laura Pérez", 7, 6, 8, 7, 6],
    ["Jorge Díaz", 10, 9, 9, 8, 7],
]


def calcular_jornada(fila):
    """Recibe la fila de un recurso de la matriz.
    Calcula la suma total de sus horas semanales y clasifica su jornada.
    Devuelve el total de horas y la clasificación."""
    total_horas = 0
    # Se empieza en la posición 1 porque la posición 0 es el nombre
    for columna in range(1, len(fila)):
        total_horas = total_horas + fila[columna]

    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_matriz(matriz):
    """Muestra la matriz de horas trabajadas en forma de tabla."""
    print("Recurso".ljust(14), end="")
    for dia in DIAS:
        print(dia[:3].rjust(6), end="")
    print()
    print("-" * 44)
    for fila in matriz:
        print(fila[0].ljust(14), end="")
        for columna in range(1, len(fila)):
            print(str(fila[columna]).rjust(6), end="")
        print()


def mostrar_informe(matriz):
    """Recorre la matriz, calcula el total y la clasificación de cada recurso
    y muestra el informe final."""
    print("Recurso".ljust(14), "Total horas".center(12), "Clasificación")
    print("-" * 44)
    recursos_sobretiempo = 0
    for fila in matriz:
        total, clasificacion = calcular_jornada(fila)
        if clasificacion == "Sobretiempo":
            recursos_sobretiempo = recursos_sobretiempo + 1
        print(fila[0].ljust(14), str(total).center(12), clasificacion)
    print("-" * 44)
    print("Recursos con sobretiempo:", recursos_sobretiempo, "de", len(matriz))


# Programa principal
print("=" * 44)
print("   CONTROL DE HORAS TRABAJADAS POR SEMANA")
print("=" * 44)
print()
print("Horas registradas por día:")
mostrar_matriz(horas_equipo)
print()
print("Informe de jornada laboral (límite:", LIMITE_HORAS, "horas):")
mostrar_informe(horas_equipo)
print("=" * 44)
