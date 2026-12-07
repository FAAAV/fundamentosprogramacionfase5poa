# ==============================================================================
# Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Estudiante: Franky Alexander Vargas Virguez
# Problema 1: Evaluación del nivel de compromiso de sesiones en plataforma digital
# ==============================================================================

def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Evalúa y clasifica el nivel de compromiso de una sesión según su duración
    (en segundos) y el número de clics realizados.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones: list) -> None:
    """
    Recorre la matriz de sesiones, invoca la función de clasificación para cada
    registro e imprime el informe final en consola.
    """
    print("=" * 55)
    print("   INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
    print("=" * 55)
    print(f"{'ID Cliente':<15} | {'Duración (s)':<14} | {'Clics':<7} | {'Compromiso'}")
    print("-" * 55)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {duracion:<14} | {clics:<7} | {nivel}")

    print("=" * 55)


def main() -> None:
    # Matriz de sesiones: [ID del Cliente, Duración en segundos, Número de clics]
    # Incluye 6 registros que cubren los escenarios Alto, Medio y Bajo
    sesiones = [
        ["CLI-101", 240, 12],  # Alto: duracion > 180 y clics > 8
        ["CLI-102", 45, 5],    # Bajo: duracion < 60
        ["CLI-103", 150, 6],   # Medio: valores intermedios
        ["CLI-104", 200, 2],   # Bajo: clics < 3 (a pesar de alta duración)
        ["CLI-105", 180, 8],   # Medio: caso borde (no supera > 180 ni > 8)
        ["CLI-106", 310, 15]   # Alto: duracion > 180 y clics > 8
    ]

    generar_informe_sesiones(sesiones)


if __name__ == "__main__":
    main()
