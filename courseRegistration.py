import streamlit as st
import pandas as pd
from datetime import time

def agregar_nueva_fila(nombre, codigo, fecha_registro, hora_inicio, hora_final, aula, maestro):
    nueva_fila = {
        "Nombre": nombre,
        "Codigo": codigo,
        "Fecha Registro": fecha_registro,
        "Hora Inicio": hora_inicio,
        "Hora Final": hora_final,
        "Aula": aula,
        "Maestro": maestro
    }

    st.session_state.table_data = pd.concat(
        [st.session_state.table_data,
         pd.DataFrame([nueva_fila])
        ],
        ignore_index = True
    )

if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns = ["Nombre", "Codigo", "Fecha Registro", "Hora Inicio", "Hora Final", "Aula", "Maestro"]
    )

st.title("Registro de Asignaturas Matriculadas")

with st.form("matricula_form", clear_on_submit=True):
    nombre = st.text_input("Asignatura")
    codigo = st.text_input("Código Asignatura")
    fecha_registro = st.date_input("Fecha de Registro")
    hora_inicio = st.time_input("Hora Inicio", value=time(8, 0), step=600)
    hora_final = st.time_input("Hora Final", value=time(8, 0), step=600)
    aula = st.text_input("Aula")
    maestro = st.text_input("Maestro")
    

    matricular_button = st.form_submit_button("Matricular Clase")
    

    if matricular_button:
        agregar_nueva_fila(nombre, codigo, fecha_registro, hora_inicio, hora_final, aula, maestro)
        st.success(f"Asignatura '{nombre}' matriculada exitosamente!")

st.dataframe(st.session_state.table_data)

col1, = st.columns(1)

with col1:
    if st.button("Limpiar"):
        st.session_state.table_data = pd.DataFrame(
            columns = ["Nombre", "Codigo", "Fecha Registro", "Hora Inicio", "Hora Final", "Aula", "Maestro"]
        )

        st.rerun()