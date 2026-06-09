
import pandas as pd
import numpy as np


def pipeline_etl(ruta_entrada: str, ruta_salida: str) -> pd.DataFrame:
    """
    Pipeline de ETL optimizado para el dataset de Retail Marketing.
    Resuelve los pasos 3 al 10 y el paso 13 de la prueba técnica.
    """
    print("[INFO] Iniciando Pipeline de ETL...")

    # 1 y 3. Carga de datos
    df = pd.read_csv(ruta_entrada)

    # 4. Eliminar duplicados
    registros_antes = len(df)
    df = df.drop_duplicates()
    print(f"[INFO] Duplicados eliminados: {registros_antes - len(df)} filas.")

    # 5 y 6. Corregir inconsistencias y valores nulos en métricas clave
    metricas_numericas = ['Impressions', 'Clicks',
                          'Spend', 'Units', 'Sales', 'ROAS']
    for col in metricas_numericas:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

    # Limpieza de strings en columnas categóricas
    df['RETAIL'] = df['RETAIL'].astype(str).str.strip().str.upper()
    df['CATEGORIA'] = df['CATEGORIA'].astype(str).str.strip()

    # 7. Crear columnas adicionales: dia y mes
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    # Si hay fechas rotas las eliminamos para no arruinar la línea de tiempo
    df = df.dropna(subset=['Date'])
    df['dia'] = df['Date'].dt.day
    df['mes'] = df['Date'].dt.month

    # 8. Convertir las impresiones en miles (000)
    df['Impressions_miles'] = df['Impressions'] / 1000.0

    # 9. Agregar columna y calcular el Costo por Unidad (Spend / Units)
    # Evitamos la división por cero usando np.where
    df['costo_por_unidad'] = np.where(
        df['Units'] > 0, df['Spend'] / df['Units'], 0.0)

    # 10. Crear columna "Best Practice" basado en ROAS > 20
    df['Best Practice'] = np.where(df['ROAS'] > 20, 'BP', 'Normal')

    # 13. Guardar base de datos transformada
    df.to_csv(ruta_salida, index=False)
    print(f"[SUCCESS] Datos limpios guardados exitosamente en: {ruta_salida}")

    return df
