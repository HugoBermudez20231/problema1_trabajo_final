
"""
problema1_sesiones.py
Autor: Hugo Egner Bermúdez Guayara
Fase 5
"""

from typing import List, Any, Dict

# -------------------------------
# Funciones principales
# -------------------------------

def validar_sesion(sesion: List[Any]) -> bool:
    """
    Verifica que la sesión tenga datos válidos:
    - ID no vacío
    - Duración numérica positiva
    - Clics numéricos positivos
    """
    if len(sesion) != 3:
        return False
    id_cliente, duracion, clics = sesion
    if not id_cliente or not isinstance(duracion, (int, float)) or not isinstance(clics, (int, float)):
        return False
    if duracion < 0 or clics < 0:
        return False
    return True


def clasificar_compromiso(duracion: float, clics: int) -> str:
    """
    Clasifica el nivel de compromiso según duración y clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz: List[List[Any]]) -> Dict[str, str]:
    """
    Genera un informe con el ID del cliente y su clasificación.
    """
    informe = {}
    for sesion in matriz:
        if validar_sesion(sesion):
            id_cliente, duracion, clics = sesion
            nivel = clasificar_compromiso(duracion, clics)
            informe[id_cliente] = nivel
        else:
            print(f"Sesión inválida: {sesion}")
    return informe


# -------------------------------
# Datos de ejemplo
# -------------------------------

SESIONES_CLIENTES = [
    ["C001", 200, 10],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 190, 9],
    ["C005", 70, 1],
]

# -------------------------------
# Ejecución principal
# -------------------------------

if __name__ == "__main__":
    print("Evaluación del nivel de compromiso de sesiones\n")
    informe_final = generar_informe(SESIONES_CLIENTES)

    print("Informe de resultados:")
    for cliente, nivel in informe_final.items():
        print(f"Cliente {cliente}: Compromiso {nivel}")