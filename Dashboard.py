import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")
st.title("Dashboard con Streamlit")
st.markdown("---")

@st.cache_data
def carga_datos():
    csv_archivo = 'output.csv'
    df = pd.read_csv(csv_archivo)
    total_ventas =  df['Ventas'].sum()
    cantidad_ventas =  df['Ventas'].count()
    tasa_conversion = 0.045
    return total_ventas, cantidad_ventas, tasa_conversion, df

total_ventas, cantidad_ventas, tasa_conversion, datos_df = carga_datos()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Ventas Totales", 
        value=f"${total_ventas:,.0f}", 
    )

with col2:
    st.metric(
        label="Cantidad de Ventas", 
        value=f"{cantidad_ventas:,}",
    )

with col3:
    st.metric(
        label="Tasa Conversión", 
        value=f"{tasa_conversion * 100:.2f}%",
    )

st.markdown("---")

col_grafico1, col_grafico2 = st.columns(2)

with col_grafico1:
    st.subheader("Tendencia de Ventas")
    fig_linea = px.line(
        datos_df, 
        x='Fecha', 
        y='Ventas', 
        title='Ventas Acumuladas Diarias',
        template='streamlit'
    )
    st.plotly_chart(fig_linea, use_container_width=True) 

with col_grafico2:
    st.subheader("Unidades Vendidas por Región")
    datos_agrupados = datos_df.groupby('Región')['Unidades'].sum().reset_index()
    fig_barras = px.bar(
        datos_agrupados, 
        x='Región', 
        y='Unidades', 
        title='Distribución Regional',
        color='Región',
        template='streamlit'
    )
    st.plotly_chart(fig_barras, use_container_width=True) 