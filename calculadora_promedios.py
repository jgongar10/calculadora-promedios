"""Calculadora de promedios escolares.

Permite ingresar materias y sus calificaciones (de 0 a 10), calcular el promedio
general, clasificar materias aprobadas y reprobadas según un umbral, e identificar
las calificaciones extremas (máxima y mínima) usando programación estructurada.
"""

UMBRAL_APROBACION = 5.0
CALIFICACION_MINIMA = 0.0
CALIFICACION_MAXIMA = 10.0


def ingresar_calificaciones():
    """Solicita al usuario nombres de materias y sus calificaciones (0 a 10).

    Retorna:
        tuple: Dos listas paralelas (materias, calificaciones).
    """
    materias = []
    calificaciones = []

    print("=== Registro de Calificaciones ===")
    print("Escriba 'salir' como nombre de materia si desea finalizar sin añadir más.\n")

    while True:
        while True:
            try:
                nombre_materia = input(
                    "Ingrese el nombre de la materia (o 'salir' para terminar): "
                ).strip()
            except EOFError:
                return materias, calificaciones

            if not nombre_materia:
                print("Error: El nombre de la materia no puede estar vacío.")
                continue
            break

        if nombre_materia.lower() == "salir":
            break

        while True:
            try:
                entrada_nota = input(
                    f"Ingrese la calificación de '{nombre_materia}' (0 a 10): "
                ).strip()
            except EOFError:
                return materias, calificaciones

            try:
                calificacion = float(entrada_nota.replace(",", "."))
            except ValueError:
                print("Error: Debe ingresar un valor numérico válido (ejemplo: 7.5).")
                continue

            if CALIFICACION_MINIMA <= calificacion <= CALIFICACION_MAXIMA:
                break

            print(
                f"Error: La calificación debe estar entre "
                f"{CALIFICACION_MINIMA:.0f} y {CALIFICACION_MAXIMA:.0f}."
            )

        materias.append(nombre_materia)
        calificaciones.append(calificacion)

        while True:
            try:
                continuar = input("¿Desea ingresar otra materia? (s/n): ").strip().lower()
            except EOFError:
                return materias, calificaciones

            if continuar in ("s", "si", "sí"):
                print()
                break
            if continuar in ("n", "no"):
                return materias, calificaciones

            print("Error: Respuesta no válida. Ingrese 's' para sí o 'n' para no.")

    return materias, calificaciones


def calcular_promedio(calificaciones):
    """Calcula el promedio aritmético de una lista de calificaciones.

    Args:
        calificaciones (list): Lista de valores numéricos.

    Retorna:
        float: Promedio general, o 0.0 si la lista está vacía.
    """
    if not calificaciones:
        return 0.0

    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=UMBRAL_APROBACION):
    """Determina qué materias están aprobadas y reprobadas según el umbral.

    Args:
        calificaciones (list): Lista de calificaciones numéricas.
        umbral (float): Calificación mínima para aprobar (por defecto 5.0).

    Retorna:
        tuple: Dos listas con los índices (aprobadas, reprobadas).
    """
    aprobadas = []
    reprobadas = []

    for indice, calificacion in enumerate(calificaciones):
        if calificacion >= umbral:
            aprobadas.append(indice)
        else:
            reprobadas.append(indice)

    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    """Identifica los índices de la calificación más alta y la más baja.

    Args:
        calificaciones (list): Lista de calificaciones numéricas.

    Retorna:
        tuple: (indice_max, indice_min), o (None, None) si la lista está vacía.
    """
    if not calificaciones:
        return None, None

    indice_max = 0
    indice_min = 0

    for indice in range(1, len(calificaciones)):
        if calificaciones[indice] > calificaciones[indice_max]:
            indice_max = indice
        if calificaciones[indice] < calificaciones[indice_min]:
            indice_min = indice

    return indice_max, indice_min


def mostrar_resumen(
    materias,
    calificaciones,
    promedio,
    aprobadas,
    reprobadas,
    indice_max,
    indice_min,
    umbral=UMBRAL_APROBACION,
):
    """Muestra en consola el resumen completo de las calificaciones procesadas."""
    print("\n" + "=" * 45)
    print("           RESUMEN DE CALIFICACIONES")
    print("=" * 45)

    print("\nMaterias y calificaciones:")
    for indice in range(len(materias)):
        print(f"  - {materias[indice]}: {calificaciones[indice]:.2f}")

    print(f"\nPromedio general: {promedio:.2f}")

    print(f"\nMaterias aprobadas (>= {umbral:.1f}):")
    if aprobadas:
        for indice in aprobadas:
            print(f"  - {materias[indice]}: {calificaciones[indice]:.2f}")
    else:
        print("  Ninguna")

    print(f"\nMaterias reprobadas (< {umbral:.1f}):")
    if reprobadas:
        for indice in reprobadas:
            print(f"  - {materias[indice]}: {calificaciones[indice]:.2f}")
    else:
        print("  Ninguna")

    print("\nCalificaciones extremas:")
    print(
        f"  - Mejor calificación: {materias[indice_max]} "
        f"({calificaciones[indice_max]:.2f})"
    )
    print(
        f"  - Peor calificación:  {materias[indice_min]} "
        f"({calificaciones[indice_min]:.2f})"
    )
    print("=" * 45)


def main():
    """Función principal que coordina el flujo de la calculadora de promedios."""
    print("Bienvenido/a a la Calculadora de Promedios Escolares\n")

    try:
        materias, calificaciones = ingresar_calificaciones()
    except KeyboardInterrupt:
        print("\n\nEntrada cancelada por el usuario.")
        print("Gracias por utilizar la calculadora de promedios. ¡Hasta pronto!")
        return

    if not materias:
        print("\nNo se ingresaron materias. No es posible calcular el promedio.")
    else:
        promedio = calcular_promedio(calificaciones)
        aprobadas, reprobadas = determinar_estado(calificaciones, UMBRAL_APROBACION)
        indice_max, indice_min = encontrar_extremos(calificaciones)
        mostrar_resumen(
            materias,
            calificaciones,
            promedio,
            aprobadas,
            reprobadas,
            indice_max,
            indice_min,
            UMBRAL_APROBACION,
        )

    print("\nGracias por utilizar la calculadora de promedios. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
