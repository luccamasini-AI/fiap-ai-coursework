import streamlit as st
import requests
import pandas as pd
import time
import os

API_URL = os.getenv("DASHBOARD_API_URL", "http://localhost:8000/dashboard")
POLLING_INTERVAL = int(os.getenv("DASHBOARD_POLLING_INTERVAL", "2"))

st.set_page_config(
    page_title="FORZY - Gêmeo Digital",
    page_icon="⚙️",
    layout="wide"
)

def render_header():
    st.title("⚙️ FORZY - Monitoramento de Gêmeo Digital Híbrido")
    st.markdown("Painel de monitoramento preditivo integrado com inferência híbrida (Machine Learning Clássico e Quântico).")

def fetch_data() -> dict | None:
    """Busca os dados de histórico do backend e trata possíveis quedas."""
    try:
        response = requests.get(API_URL, timeout=3)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None

def render_ai_diagnostics(status: str, risk: float, confidence: float, model: str):
    st.markdown("### 🧠 Diagnóstico de Inteligência Artificial")
    status_color = "🟢" if "Normal" in status else "🟡" if "Alerta" in status else "🔴"
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Status do Motor", f"{status_color} {status}")
    col2.metric("Risco de Falha", f"{risk}%")
    col3.metric("Confiança do Modelo", f"{confidence}%")
    col4.metric("Modelo Utilizado", model)
    st.markdown("---")

def render_telemetry(latest_record: dict):
    st.markdown("### 📡 Telemetria dos Sensores (Tempo Real)")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Vibração (RMS)", f"{latest_record.get('vibration_rms', 0)} mm/s")
    col2.metric("Temperatura", f"{latest_record.get('temperature_c', 0)} °C")
    col3.metric("Pressão", f"{latest_record.get('pressure_psi', 0)} PSI")
    col4.metric("Harmônicos (THD)", f"{latest_record.get('harmonics_thd', 0)} %")
    st.markdown("---")

def render_charts(df: pd.DataFrame):
    if "human_time" not in df.columns:
        return
        
    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.markdown("**Vibração ao longo do tempo (mm/s)**")
        st.line_chart(df.set_index("human_time")["vibration_rms"], color="#1f77b4")
        
    with chart_col2:
        st.markdown("**Risco de Falha Projetado (%)**")
        st.area_chart(df.set_index("human_time")["risk_pct"], color="#d62728")

def main_loop():
    render_header()
    placeholder = st.empty()

    while True:
        data = fetch_data()

        with placeholder.container():
            if not data or not data.get("history"):
                st.warning("⏳ Aguardando conexão com a API e dados do sensor IoT...")
            else:
                history = data["history"]
                
                render_ai_diagnostics(
                    status=data.get("current_status", "Desconhecido"),
                    risk=data.get("current_risk", 0.0),
                    confidence=data.get("current_confidence", 0.0),
                    model=data.get("current_model", "-")
                )
                
                render_telemetry(history[-1])
                
                df = pd.DataFrame(history)
                render_charts(df)

        time.sleep(POLLING_INTERVAL)

if __name__ == "__main__":
    main_loop()
