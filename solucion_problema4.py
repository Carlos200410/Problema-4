# =============================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca Digital
# Enfoque: Programación Estructurada bajo el lenguaje Python
# =============================================================================

def contar_titulos_filtrados(matriz_peliculas, umbral_calificacion, anio_limite):
    """
    Módulo (función) encargado de recorrer la matriz de películas y contar 
    cuántas cumplen simultáneamente con los criterios de calificación y año.
    """
    contador = 0
    
    # Recorremos cada fila (película) de la matriz
    for pelicula in matriz_peliculas:
        # Extraemos los datos basándonos en la estructura de la matriz:
        # [Título, Año de Lanzamiento, Calificación, Género]
        anio = pelicula[1]
        calificacion = pelicula[2]
        
        # Lógica de Negocio: Evaluar si cumple con ambos criterios (Y lógico)
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            
    return contador


def main():
    print("=========================================================")
    print("      SISTEMA DE AUDITORÍA - VIDEOTECA DIGITAL           ")
    print("=========================================================\n")
    
    # R1: Inicializar la matriz de datos con 7 títulos (Datos iniciales)
    videoteca = [
        ["Ben 10: El Secreto del Omnitrix", 2007, 9, "Animación / Ciencia Ficción"],
        ["Max Steel: El Peligro de Extinción", 2004, 8, "Animación / Acción"],
        ["Slugterra: El Regreso de las Babosas", 2014, 7, "Animación / Aventura"],
        ["El Renacido", 2015, 9, "Drama / Aventura"],
        ["Pixeles", 2015, 5, "Comedia / Ciencia Ficción"],
        ["Interestelar", 2014, 10, "Ciencia Ficción"],
        ["Upgrade: Máquina Asesina", 2018, 7, "Acción / Sci-Fi"]
    ]
    
    # R2: Capturar Parámetros de Búsqueda (Entradas por teclado)
    try:
        print("Introduzca los criterios de búsqueda para la auditoría:")
        umbral_calif = float(input("1. Ingrese el umbral de calificación mínima (1 al 10): "))
        anio_lim = int(input("2. Ingrese el año de lanzamiento límite (ej. 2010): "))
        print("\n---------------------------------------------------------")
        
        # Validar que la calificación esté dentro del rango permitido
        if umbral_calif < 1 or umbral_calif > 10:
            print("Error: La calificación debe estar en el rango de 1 a 10.")
            return

        # R3: Llamar al módulo para evaluar los criterios y obtener el conteo
        total_coincidencias = contar_titulos_filtrados(videoteca, umbral_calif, anio_lim)
        
        # R4: Mostrar Informe de Resultados (Salida)
        print("                  INFORME DE RESULTADOS                  ")
        print("---------------------------------------------------------")
        print(f"Resultados para: Calificación >= {umbral_calif} y Año >= {anio_lim}")
        print(f"Total de títulos que cumplen con ambos criterios: {total_coincidencias}")
        print("=========================================================")
        
    except ValueError:
        print("\n[Error]: Por favor, ingrese valores numéricos válidos.")

# Punto de entrada para la ejecución del programa estructurado
if __name__ == "__main__":
    main()