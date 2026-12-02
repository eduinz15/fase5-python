# ==============================================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# Curso: Fundamentos de Programación (Código: 213022)
# Actividad: Fase 5 - Evaluación Final POA (Problema 5)
# Estudiante: Eduin David Zambrano Correa
# Programa: Ingeniería Electrónica
# Centro / CEAD: Valledupar
# Grupo: 69
# ==============================================================================


def evaluar_jornadas(matriz_recursos):
    """
    Calcula el total de horas semanales (lunes a viernes) por recurso
    y clasifica su jornada según el umbral de 40 horas.
    """
    umbral_horas = 40
    resultados = []

    for recurso in matriz_recursos:
        nombre = recurso[0]
        horas_semana = recurso[1:6]  # Lunes a Viernes
        total_horas = sum(horas_semana)

        if total_horas > umbral_horas:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        resultados.append({
            "nombre": nombre,
            "total_horas": total_horas,
            "clasificacion": clasificacion,
        })

    return resultados


def mostrar_reporte(resultados):
    print("\n=== REPORTE SEMANAL DE JORNADA LABORAL ===")
    for item in resultados:
        print(
            f"Recurso: {item['nombre']} | "
            f"Total horas: {item['total_horas']:g} | "
            f"Jornada: {item['clasificacion']}"
        )


def main():
    # Formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Torres", 8, 8, 8, 8, 8],         # 40 -> Horario estándar
        ["Carlos Gómez", 9, 8.5, 9, 8, 7.5],  # 42 -> Sobretiempo
        ["Laura Pérez", 8, 7, 8, 8, 6],       # 37 -> Horario estándar
        ["Diego Ruiz", 10, 9, 8, 9, 8],       # 44 -> Sobretiempo
    ]

    reporte = evaluar_jornadas(matriz_horas)
    mostrar_reporte(reporte)


if __name__ == "__main__":
    main()
