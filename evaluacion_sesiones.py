"""
Fase 5 - Evaluación Final POA (Código 213022)
Problema 1: Evaluación de nivel de compromiso en sesiones de clientes.
"""


def clasificar_compromiso(duracion_seg: int, clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión según duración (s) y clics.
    - 'Alto': duración > 180 s y clics > 8
    - 'Bajo': duración < 60 s o clics < 3
    - 'Medio': cualquier otro caso
    """
    if duracion_seg > 180 and clics > 8:
        return "Alto"
    elif duracion_seg < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(sesiones: list) -> None:
    """Imprime el informe con el ID del cliente y su clasificación final."""
    print("=== INFORME DE COMPROMISO DE SESIONES ===")
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"Cliente: {id_cliente} | Clasificación: {nivel}")


def main() -> None:
    # Matriz: [ID del Cliente, Duración de la sesión (en segundos), Número de clics]
    matriz_sesiones = [
        ["CLI-001", 240, 12],  # Alto (>180s y >8 clics)
        ["CLI-002", 45, 5],    # Bajo (<60s)
        ["CLI-003", 120, 6],   # Medio
        ["CLI-004", 210, 2],   # Bajo (<3 clics)
        ["CLI-005", 190, 9],   # Alto (>180s y >8 clics)
        ["CLI-006", 95, 4],    # Medio
    ]

    generar_informe_compromiso(matriz_sesiones)


if __name__ == "__main__":
    main()