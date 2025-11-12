import streamlit as st
import pandas as pd
from datetime import datetime
import os

FILE_PATH = "registro_actividades.csv"

# Cargar datos existentes
if os.path.exists(FILE_PATH):
    df = pd.read_csv(FILE_PATH)
else:
    df = pd.DataFrame(columns=["FechaHora", "Actividad", "Detalle"])

st.title("⚡ Registro rápido de actividades")

# Campo opcional para detalle
detalle = st.text_input("Detalle (opcional, puedes dejarlo vacío)")

# Actividades base
actividades = {
    "✉️": "Correo",
    "📞": "Llamada",
    "🧑‍💼": "Junta",
    "🎯": "Atención a jefe",
    "🌐": "Visita a portal",
    "🙋‍♂️": "Atención a empleados"
}

st.markdown("### Selecciona una actividad:")

# Mostrar botones Entrada y Salida por actividad
for simbolo_base, nombre in actividades.items():
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"{simbolo_base}📥 {nombre}"):
            nueva_fila = {
                "FechaHora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Actividad": f"{simbolo_base}📥 {nombre}",
                "Detalle": detalle
            }
            df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)
            df.to_csv(FILE_PATH, index=False)
            st.success(f"Registrado: {simbolo_base}📥 {nombre}")
    with col2:
        if st.button(f"{simbolo_base}📤 {nombre}"):
            nueva_fila = {
                "FechaHora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Actividad": f"{simbolo_base}📤 {nombre}",
                "Detalle": detalle
            }
            df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)
            df.to_csv(FILE_PATH, index=False)
            st.success(f"Registrado: {simbolo_base}📤 {nombre}")

# Mostrar historial
st.subheader("📋 Historial de actividades")
st.dataframe(df[::-1])
