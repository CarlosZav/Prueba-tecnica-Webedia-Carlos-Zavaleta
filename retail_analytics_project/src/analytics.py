import pandas as pd


def generar_reportes_agrupados(df: pd.DataFrame):
    """
    Resuelve los pasos 11 y 12 de la prueba.
    Genera resúmenes por categoría de mayor a menor.
    """
    # 11. Tabla organizada de mayor a menor por volumen de Ventas (Sales)
    tabla_categorias = (
        df.groupby('CATEGORIA')['Sales']
        .sum()
        .reset_index()
        .sort_values(by='Sales', ascending=False)
    )

    # 12. Tabla con % del gasto total (Spend) invertido para cada categoría (se guardan desde el notebook)
    gasto_total = df['Spend'].sum()
    tabla_gasto = df.groupby('CATEGORIA')['Spend'].sum().reset_index()

    if gasto_total > 0:
        tabla_gasto['pct_gasto_total'] = (
            tabla_gasto['Spend'] / gasto_total) * 100
    else:
        tabla_gasto['pct_gasto_total'] = 0.0

    tabla_gasto = tabla_gasto.sort_values(
        by='pct_gasto_total', ascending=False)

    return tabla_categorias, tabla_gasto


def calcular_tendencia_y_variaciones(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula la tendencia de ventas por mes y sus variaciones porcentuales MoM.
    """
    tendencia = df.groupby('mes')['Sales'].sum(
    ).reset_index().sort_values(by='mes')

    # Variación porcentual mes a mes
    tendencia['variacion_pct_mensual'] = tendencia['Sales'].pct_change() * 100

    # Limpiar el primer mes
    tendencia['variacion_pct_mensual'] = tendencia['variacion_pct_mensual'].fillna(
        0.0)
    return tendencia


def obtener_mejor_roas_por_retail(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula qué categoría tiene el mejor ROAS promedio para cada Retail.
    """
    roas_agrupado = df.groupby(['RETAIL', 'CATEGORIA'])[
        'ROAS'].mean().reset_index()

    # Encontrar el índice del máximo ROAS por cada Retail
    idx_max = roas_agrupado.groupby('RETAIL')['ROAS'].idxmax()
    return roas_agrupado.loc[idx_max].sort_values(by='ROAS', ascending=False)
