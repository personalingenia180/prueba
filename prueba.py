
import pyodbc
import gspread
import pandas as pd
import streamlit as st

db_path=r"C:\Users\m.toledo\Desktop\ingenia.accdb"

conn_str = (
    r"Driver={Microsoft Access Driver (*.mdb, *.accdb)};"
    rf"DBQ={db_path};"
)
# Conectar
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# Ejecutar consulta
cursor.execute("SELECT * FROM incidentes")

# Mostrar resultados
#for row in cursor.fetchall():
#    print(row)


query= "SELECT * FROM incidentes WHERE ZONA LIKE '%NORO%' and ESTADO NOT LIKE '%AUDIT%' and ESTADO NOT LIKE '%sin asig%' and ESTADO NOT LIKE '%CANCEL%'"

df=pd.read_sql(query,conn)

print(df.head(10))
print(df.info)

df.to_excel("incidentes1.xlsx", index=False)

conn.close()

# Inicializamos el DataFrame en session_state para no perder datos al recargar
if "df" not in st.session_state:
    st.session_state.df = pd.DataFrame({
        "Nombre": ["Ana", "Luis"],
        "Edad": [25, 30],
        "Ciudad": ["Buenos Aires", "Córdoba"]
    })

st.title("Formulario para agregar datos a un DataFrame")

# Mostramos el DataFrame actual
st.subheader("DataFrame actual")
st.dataframe(st.session_state.df)

# Creamos un formulario
with st.form("formulario_agregar"):
    nombre = st.text_input("Nombre")
    edad = st.number_input("Edad", min_value=0, max_value=120, step=1)
    ciudad = st.text_input("Ciudad")
    
    # Botón de envío del formulario
    submit = st.form_submit_button("Agregar fila")

# Cuando se envía el formulario
if submit:
    # Creamos un diccionario con los nuevos datos
    nuevo = {"Nombre": nombre, "Edad": edad, "Ciudad": ciudad}
    # Lo agregamos al DataFrame en session_state
    st.session_state.df = pd.concat(
        [st.session_state.df, pd.DataFrame([nuevo])],
        ignore_index=True
    )
    st.success("Fila agregada con éxito!")
    st.dataframe(st.session_state.df)

from pyngrok import ngrok
import os

# Puerto de Streamlit
port = 8501

# Crear túnel público con ngrok
public_url = ngrok.connect(port)
print("🚀 Tu app de Streamlit estará disponible en esta URL:")
print(public_url)

# Ejecutar Streamlit en ese puerto
os.system(f"C:/Users/m.toledo/AppData/Local/Programs/Python/Python313/python.exe -m streamlit run C:/Users/m.toledo/Desktop/prueba.py --server.port {port}")

