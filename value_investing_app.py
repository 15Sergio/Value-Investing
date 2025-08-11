import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Value Investing", layout="wide")

st.title("Value Investing")

# Entrada ticker
ticker_input = st.text_input("Introduce el ticker de la empresa (ej: AAPL, MSFT):").upper()

# Botón para descargar datos financieros (simulado por ahora)
if st.button("Descargar datos históricos"):
    if ticker_input == "":
        st.error("Por favor, introduce un ticker válido.")
    else:
        st.success(f"Extrayendo datos para {ticker_input}...")

        # Descargar datos históricos financieros con yfinance (últimos 5 años)
        try:
            data = yf.Ticker(ticker_input)
            hist = data.history(period="5y")
            
            # Mostrar gráfica cotización interactiva tipo velas (OHLC)
            st.subheader("Gráfica de cotización (últimos 5 años)")
            fig = go.Figure(data=[go.Candlestick(
                x=hist.index,
                open=hist['Open'],
                high=hist['High'],
                low=hist['Low'],
                close=hist['Close'],
                name="OHLC"
            )])
            fig.update_layout(xaxis_rangeslider_visible=True)
            st.plotly_chart(fig, use_container_width=True)

            # Mostrar volumen
            st.subheader("Volumen de negociación")
            fig_vol = go.Figure(data=[go.Bar(
                x=hist.index,
                y=hist['Volume'],
                name="Volumen"
            )])
            st.plotly_chart(fig_vol, use_container_width=True)

            # Datos financieros históricos (simulado)
            st.subheader("Datos financieros trimestrales (ejemplo)")
            # Aquí pondremos más adelante la extracción real de reportes
            df_example = pd.DataFrame({
                'Trimestre': ['2024 Q1', '2023 Q4', '2023 Q3', '2023 Q2'],
                'Ingresos (M USD)': [1000, 950, 980, 940],
                'EBITDA (M USD)': [300, 280, 290, 275],
                'Deuda neta (M USD)': [500, 520, 530, 540],
                'P/E': [15, 16, 15.5, 15.8]
            })
            st.dataframe(df_example)

            # Gráficos financieros básicos con ejemplo
            st.subheader("Evolución EBITDA y Deuda neta")
            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=df_example['Trimestre'], y=df_example['EBITDA (M USD)'], mode='lines+markers', name='EBITDA'))
            fig2.add_trace(go.Scatter(x=df_example['Trimestre'], y=df_example['Deuda neta (M USD)'], mode='lines+markers', name='Deuda neta'))
            st.plotly_chart(fig2, use_container_width=True)

        except Exception as e:
            st.error(f"Error al descargar datos: {e}")

