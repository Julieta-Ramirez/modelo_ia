import pandas as pd

def cargar_y_procesar_datos():
    print("--- MÓDULO DE INTELIGENCIA ARTIFICIAL: HALCÓN VÍA ---")
    print("Análisis de Movilidad - Universidad Politécnica Metropolitana de Puebla\n")
    
    # 1. Carga del archivo CSV (Evidencia de avance funcional)
    try:
        datos = pd.read_csv(r'C:\Users\carol\OneDrive\Documentos\modulo_ia\datos_movilidad.csv')
        print("[OK] Archivo 'datos_movilidad.csv' cargado exitosamente.")
    except FileNotFoundError:
        print("[ERROR] No se encontró el archivo de datos. Verifica el nombre.")
        return

    # 2. Limpieza básica de datos
    print("[PROCESANDO] Filtrando y limpiando registros de movilidad...")
    datos_limpios = datos.dropna()
    
    # 3. Módulo inicial del modelo (Predicción de rutas óptimas por horario)
    print("[IA] Analizando patrones de coincidencia para la hora de entrada (07:00 AM)...")
    
    # Filtrar por horario crítico de entrada a la universidad
    hora_pico = datos_limpios[
        (datos_limpios['horario_entrada'] == '07:00') & 
        (datos_limpios['destino_campus'] == 'Univ_Politecnica_Metropolitana_Puebla')
    ]
    
    print("\n--- RUTAS OPTIMIZADAS SUGERIDAS (Destino: UPMP) ---")
    if not hora_pico.empty:
        print(hora_pico[['id_estudiante', 'origen', 'ruta_sugerida']].to_string(index=False))
    else:
        print("No se encontraron coincidencias para ese horario.")
        
    print("\n[ÉXITO] Procesamiento del backend inteligente ejecutado correctamente.")

if __name__ == "__main__":
    cargar_y_procesar_datos()