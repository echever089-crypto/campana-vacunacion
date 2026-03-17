import streamlit as st
import pandas as pd
from datetime import date

# Configuración de la página
st.set_page_config(page_title="Vacunación Mascotas 2026", page_icon="🐾")

# Título e Imagen
st.title("🐾 Pre-registro de Vacunación")
st.subheader("Jornada Institucional - 20 de Mayo de 2026")

st.markdown("""
Ayúdanos a proteger a los que más quieres. Completa los datos para asignar el punto de vacunación más cercano a tu hogar.
""")

# Formulario
with st.form("encuesta_vacunacion"):
    correo = st.text_input("Correo electrónico")
    
    requiere = st.radio("1. ¿Requiere vacunar a su mascota?", ["Sí", "No"])
    
    comuna = st.selectbox("2. Seleccione su Comuna o Corregimiento", [
        "Comuna 1 - Popular", "Comuna 7 - Robledo", "Comuna 11 - Laureles", 
        "Comuna 16 - Belén", "Corregimiento - San Antonio de Prado" # Aquí pondremos todas luego
    ])
    
    mascota = st.selectbox("3. Tipo de mascota y edad", [
        "Perro - Cachorro", "Perro - Adulto", "Gato - Cachorro", "Gato - Adulto"
    ])
    
    horario = st.radio("4. Franja horaria preferida", ["Mañana (8am-12pm)", "Tarde (1pm-5pm)"])
    
    acepta = st.checkbox("Autorizo el tratamiento de mis datos personales (Ley 1581 de 2012)")
    
    boton = st.form_submit_button("Enviar Registro")

    if boton:
        if acepta and correo:
            st.success(f"¡Gracias! Registro recibido para la zona {comuna}. Te enviaremos un correo a {correo}.")
        else:
            st.error("Por favor completa tu correo y acepta los términos legales.")
