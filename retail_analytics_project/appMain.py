# app.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Módulos del proyecto
from src.etl import pipeline_etl
from src.analytics import generar_reportes_agrupados, calcular_tendencia_y_variaciones

# ==============================================================================
# 1. CONFIGURACIÓN DE LA UI & ESTILOS PREMIUM
# ==============================================================================
st.set_page_config(
    page_title="Retail Performance Analytics",
    layout="wide",
    page_icon="🎯"
)

# Inyección de CSS para customizar los componentes y elevar el acabado visual
st.markdown("""
    <style>
        /* Estilizado de contenedores de métricas */
        [data-testid="stMetricValue"] {
            font-size: 2rem !important;
            font-weight: 700 !important;
            color: #1E3A8A !important;
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.9rem !important;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: #4B5563 !important;
        }
        .css-1r6g78m {
            background-color: #F9FAFB;
            padding: 1.5rem;
            border-radius: 0.75rem;
            border: 1px solid #E5E7EB;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        }
    </style>
""", unsafe_allow_html=True)

# ==============================================================================
# 2. CAPA DE DATOS AUTOMATIZADA (CON CACHÉ)
# ==============================================================================
RUTA_RAW = "data/raw/PRUEBA TECNICA DATABASE.csv"
RUTA_PROCESSED = "data/processed/base_datos_transformada.csv"


@st.cache_data(show_spinner="Procesando orquestación de datos...")
def cargar_datos_seguros():
    return pipeline_etl(RUTA_RAW, RUTA_PROCESSED)


df_base = cargar_datos_seguros()

# ==============================================================================
# 3. CONTROL DE FILTROS EN BARRA LATERAL (SIDEBAR)
# ==============================================================================
st.sidebar.title("🎛️ Panel de Control")
st.sidebar.markdown("Filtra la base de datos de manera dinámica:")

lista_retailers = sorted(df_base['RETAIL'].unique())
retailers_sel = st.sidebar.multiselect(
    "Canales Retail", options=lista_retailers, default=lista_retailers)

lista_categorias = sorted(df_base['CATEGORIA'].unique())
categorias_sel = st.sidebar.multiselect(
    "Categorías de Producto", options=lista_categorias, default=lista_categorias)

# Aplicación estricta de filtros sobre el DataFrame
df_filtrado = df_base[
    (df_base['RETAIL'].isin(retailers_sel)) &
    (df_base['CATEGORIA'].isin(categorias_sel))
]

# ==============================================================================
# 4. DISEÑO DE LA INTERFAZ PRINCIPAL
# ==============================================================================
st.title("🎯 Retail Marketing Performance Dashboard")
st.markdown("Plataforma BI de alta fidelidad para la evaluación de atribución, inversión y temporalidad de campañas.")

# Verificación defensiva contra dataframes vacíos debido a filtros cruzados
if df_filtrado.empty:
    st.error(
        "⚠️ **No hay datos disponibles para la combinación de filtros seleccionada.**")
    st.info("Por favor, selecciona al menos un Retail y una Categoría en la barra lateral para reconstruir las gráficas.")
else:
    # 4.1 Fila de KPIs Principales (Métricas de la prueba técnica)
    st.markdown("---")
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

    with kpi_col1:
        st.metric(label="Ventas Consolidadas",
                  value=f"${df_filtrado['Sales'].sum():,.2f}")
    with kpi_col2:
        st.metric(label="Presupuesto Invertido",
                  value=f"${df_filtrado['Spend'].sum():,.2f}")
    with kpi_col3:
        roas_medio = df_filtrado['ROAS'].mean()
        # Dinámicamente alertamos si el ROAS es bajo o saludable
        st.metric(label="ROAS Promedio", value=f"{roas_medio:.2f}x")
    with kpi_col4:
        ctr_global = (df_filtrado['Clicks'].sum(
        ) / df_filtrado['Impressions'].sum() * 100) if df_filtrado['Impressions'].sum() > 0 else 0
        st.metric(label="CTR Global", value=f"{ctr_global:.2f}%")

    # 4.2 ARQUITECTURA DE INFORMACIÓN MEDIANTE PESTAÑAS (TABS)
    st.markdown("---")
    tab_overview, tab_categories, tab_efficiency = st.tabs([
        "📈 Visión Temporal & Cuota",
        "🏷️ Rendimiento por Categoría",
        "🎯 Eficiencia Publicitaria"
    ])

    # --------------------------------------------------------------------------
    # PESTAÑA 1: VISIÓN TEMPORAL & CUOTA
    # --------------------------------------------------------------------------
    with tab_overview:
        col_linea, col_pie = st.columns([2, 1])

        with col_linea:
            st.subheader("Tendencia de Facturación Mensual y Variación MoM")
            df_tendencia = calcular_tendencia_y_variaciones(df_filtrado)

            # Gráfico Dual Premium corregido
            fig_trend = go.Figure()
            fig_trend.add_trace(go.Scatter(
                x=df_tendencia['mes'], y=df_tendencia['Sales'],
                name="Ventas ($)", mode="lines+markers",
                line=dict(color="#1E3A8A", width=3)
            ))
            fig_trend.update_layout(
                template="plotly_white",
                margin=dict(l=10, r=10, t=10, b=10),
                height=380,
                xaxis=dict(title="Número de Mes", dtick=1)
            )
            st.plotly_chart(fig_trend, use_container_width=True)

        with col_pie:
            st.subheader("Cuota de Mercado")
            df_retail_share = df_filtrado.groupby(
                'RETAIL')['Sales'].sum().reset_index()
            fig_share = px.pie(
                df_retail_share, values='Sales', names='RETAIL',
                hole=0.4, color_discrete_sequence=px.colors.qualitative.Safe
            )
            fig_share.update_layout(margin=dict(
                l=10, r=10, t=10, b=10), height=380)
            st.plotly_chart(fig_share, use_container_width=True)

    # --------------------------------------------------------------------------
    # PESTAÑA 2: RENDIMIENTO POR CATEGORÍA
    # --------------------------------------------------------------------------
    with tab_categories:
        st.subheader("Análisis de Distribución de Ingresos")
        tabla_cat, _ = generar_reportes_agrupados(df_filtrado)

        fig_cat = px.bar(
            tabla_cat, x='Sales', y='CATEGORIA',
            orientation='h', color='Sales',
            color_continuous_scale='Blues',
            labels={'Sales': 'Ventas Totales ($)', 'CATEGORIA': 'Categoría'}
        )
        fig_cat.update_layout(
            template='plotly_white',
            coloraxis_showscale=False,
            height=400,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_cat, use_container_width=True)

    # --------------------------------------------------------------------------
    # PESTAÑA 3: EFICIENCIA PUBLICITARIA
    # --------------------------------------------------------------------------
    with tab_efficiency:
        st.subheader("Matriz de Atribución: Costo Unitario vs ROAS")
        st.markdown(
            "<small>*El tamaño de las esferas representa el volumen de ventas generadas.*</small>", unsafe_allow_html=True)

        # Clip para mitigar errores por valores negativos en el tamaño de burbuja
        df_filtrado['Sales_grafico'] = df_filtrado['Sales'].clip(lower=0)

        fig_scatter = px.scatter(
            df_filtrado, x='costo_por_unidad', y='ROAS',
            color='CATEGORIA', size='Sales_grafico',
            hover_data=['RETAIL', 'Sales'],
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig_scatter.update_layout(
            template='plotly_white',
            height=450,
            xaxis_title="Costo por Unidad ($)",
            yaxis_title="ROAS (Retorno de Inversión)",
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    # ==============================================================================
    # 5. DATA AUDIT TRAIL (FOOTER)
    # ==============================================================================
    st.markdown("---")
    with st.expander("🔍 Auditoría de Datos Transformados (Pipeline Completo)"):
        st.markdown(
            "Esta tabla refleja los primeros 50 registros procesados listos para su validación:")
        st.dataframe(
            df_filtrado.drop(columns=['Sales_grafico'],
                             errors='ignore').head(50),
            use_container_width=True
        )
