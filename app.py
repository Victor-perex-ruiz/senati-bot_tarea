## EL DIA DE HOY VAMOS A CREAR UN
##POR PRIMERA VEZ UN BOT DE ESCRITORIO CON UNA NUEVA HERRAMIENTA
# LLAMADA STREAMLIT QUE ES MIL VECES MEJOR QUE TKINTER O PYQT5 POR QUE 
#NOS PERMITE USAR HTML,CSS Y JAVASCRIPT PARA CREAR INTERFACES DE USUARIO
## SIN DESPLEGAR EN UN SERVIDOR

###ESTE BOT SE LLAMARA "BOT HISTORY CREATION" PUES TE AYUDARA A CREAR HISTORIAS
## Y HISTORIAS BUENAS SIN SER GENERICAS, CON PERSONALIDAD Y DE LA MANO DEL USUARIO

##tamos esperando que descague xd xd xd
##este poryecto lo documentaremos bien por que es la primera vez que hago algo como esto
# app.py
# PUNTO DE ENTRADA - Interfaz principal de Totoro

##codigo mejorado

# app.py
# Interfaz principal - limpia y profesional
# app.py
# VERSIÓN PROFESIONAL - Hoja de escritura + Consola IA
# Arquitectura: 2 columnas (1/3 consola, 2/3 hoja de trabajo)

# import streamlit as st
# import datetime
# from filters import OffTopicDetector
# from azure_client import AzureQAClient
# from redactor import Redactor


# # ============================================
# # CONFIGURACIÓN DE PÁGINA
# # ============================================
# st.set_page_config(
#     page_title="Totoro - Estudio de Escritura",
#     page_icon="📖",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# # ============================================
# # INICIALIZACIÓN DE SESIÓN
# # ============================================

# # Cliente de Azure (CORREGIDO)
# if "qa_client" not in st.session_state:
#     st.session_state.qa_client = AzureQAClient()

# if "redactor" not in st.session_state:
#     st.session_state.redactor = Redactor()

# if "detector" not in st.session_state:
#     st.session_state.detector = OffTopicDetector()

# # Historial del chat
# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         {"role": "assistant", "content": "🔥 ¡Hola! Soy Totoro, tu asistente de escritura. ¿Qué historia vamos a crear hoy? Cuéntame tu idea."}
#     ]

# # Contenido de la hoja de trabajo
# if "story_content" not in st.session_state:
#     st.session_state.story_content = """# 📖 Mi Historia

# *Comienza a escribir tu historia aquí...*

# ---

# ## Título provisional

# Érase una vez...

# """

# if "pending_suggestion" not in st.session_state:
#     st.session_state.pending_suggestion = None

# # ============================================
# # CABECERA
# # ============================================
# st.title("🎭 Totoro - Estudio de Escritura")
# st.caption("Hoja de trabajo + Asistente IA | SENATI - Módulo AI-900")

# # ============================================
# # LAYOUT DE DOS COLUMNAS
# # ============================================
# col_consola, col_hoja = st.columns([1, 2], gap="medium")

# # ============================================
# # COLUMNA IZQUIERDA: CONSOLA DE IA
# # ============================================
# with col_consola:
#     st.markdown("### 🤖 Totoro")
#     st.markdown("*Tu asistente de escritura*")
#     st.divider()
    
#     # Chat
#     chat_container = st.container(height=450)
#     with chat_container:
#         for msg in st.session_state.messages:
#             with st.chat_message(msg["role"]):
#                 st.write(msg["content"])
    
#     # Input del usuario
#     user_input = st.chat_input("Escribe aquí tu idea o pregunta...", key="consola_input")
    
#     if user_input:
#         # Agregar mensaje del usuario
#         st.session_state.messages.append({"role": "user", "content": user_input})
        
#         # Detectar off-topic
#         is_off = st.session_state.detector.is_off_topic(user_input)
        
#         with st.spinner("Totoro está pensando..."):
#             if is_off:
#                 modified_input = f"[OFF_TOPIC] {user_input}"
#                 respuesta = st.session_state.qa_client.get_response(modified_input, st.session_state.messages)
#             else:
#                 respuesta = st.session_state.qa_client.get_response(user_input, st.session_state.messages)
        
#         st.session_state.messages.append({"role": "assistant", "content": respuesta})
        
#         # Guardar sugerencia pendiente
#         if any(word in respuesta.lower() for word in ["sugiero", "podrías", "intenta", "qué tal si", "cuéntame"]):
#             st.session_state.pending_suggestion = respuesta
        
#         st.rerun()

#     # Acciones rápidas
#     st.divider()
#     st.markdown("### ⚡ Acciones rápidas")
    
#     col_btn1, col_btn2 = st.columns(2)
#     with col_btn1:
#         if st.button("📝 Nueva escena", use_container_width=True):
#             st.session_state.pending_suggestion = "Agrega una nueva escena donde el protagonista enfrenta un conflicto inesperado."
#             st.success("✅ Sugerencia lista. Ve a la hoja y haz clic en 'Aplicar sugerencia'")
#     with col_btn2:
#         if st.button("🎨 Describir personaje", use_container_width=True):
#             st.session_state.pending_suggestion = "Describe al personaje principal: ¿cómo es físicamente? ¿Qué lo motiva? ¿Qué miedo lo persigue?"
#             st.success("✅ Sugerencia lista. Ve a la hoja y haz clic en 'Aplicar sugerencia'")
    
#     if st.button("✍️ Mejorar texto", use_container_width=True):
#         st.info("📝 Modo Redactor: escribe o pega tu texto en la hoja de la derecha y usa la opción de mejorar")

# # ============================================
# # COLUMNA DERECHA: HOJA DE TRABAJO
# # ============================================
# with col_hoja:
#     st.markdown("### 📄 Hoja de trabajo")
#     st.markdown("*Escribe tu historia aquí. Se guarda automáticamente.*")
    
#     col_btn_hoja1, col_btn_hoja2, col_btn_hoja3 = st.columns(3)
#     with col_btn_hoja1:
#         if st.button("📋 Aplicar sugerencia", use_container_width=True):
#             if st.session_state.pending_suggestion:
#                 nueva_frase = f"\n\n> ✨ **Sugerencia de Totoro:** {st.session_state.pending_suggestion}\n\n"
#                 st.session_state.story_content += nueva_frase
#                 st.session_state.pending_suggestion = None
#                 st.success("✅ ¡Sugerencia aplicada a tu historia!")
#                 st.rerun()
#             else:
#                 st.warning("⚠️ No hay sugerencia pendiente. Habla con Totoro primero.")
    
#     with col_btn_hoja2:
#         if st.button("🔄 Limpiar hoja", use_container_width=True):
#             st.session_state.story_content = """# 📖 Mi Historia

# *Comienza a escribir tu historia aquí...*

# ---
# """
#             st.success("✅ Hoja limpiada. ¡A escribir!")
#             st.rerun()
    
#     with col_btn_hoja3:
#         st.download_button(
#             label="💾 Exportar historia",
#             data=st.session_state.story_content,
#             file_name=f"mi_historia_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
#             mime="text/markdown",
#             use_container_width=True
#         )
    
#     st.divider()
    
#     # Editor principal
#     story_edit = st.text_area(
#         "Tu historia",
#         value=st.session_state.story_content,
#         height=620,
#         key="story_editor",
#         label_visibility="collapsed"
#     )
    
#     if story_edit != st.session_state.story_content:
#         st.session_state.story_content = story_edit
#         st.toast("💾 Historia guardada automáticamente", icon="📌")

#     st.caption(f"✅ Auto-guardado activo | Última actualización: {datetime.datetime.now().strftime('%H:%M:%S')}")

# # ============================================
# # SIDEBAR INFORMATIVO
# # ============================================
# with st.sidebar:
#     st.markdown("## 📊 Estadísticas")
    
#     palabras = len(st.session_state.story_content.split())
#     caracteres = len(st.session_state.story_content)
    
#     st.metric("📝 Palabras escritas", f"{palabras}")
#     st.metric("🔤 Caracteres", f"{caracteres}")
#     st.metric("💬 Mensajes con Totoro", f"{len([m for m in st.session_state.messages if m['role'] == 'user'])}")
    
#     st.divider()
#     st.markdown("### 🧠 Tips")
#     st.markdown("""
#     - 💬 **Consola izquierda**: Chatea con Totoro
#     - 📄 **Hoja derecha**: Escribe tu historia
#     - 📋 **Aplicar sugerencia**: Toma las ideas de Totoro
#     - 💾 **Exportar**: Guarda tu historia como archivo
#     """)
    
#     st.divider()
#     if st.button("🗑️ Reiniciar todo", use_container_width=True):
#         st.session_state.story_content = """# 📖 Mi Historia

# *Comienza a escribir tu historia aquí...*

# ---

# ## Título provisional

# Érase una vez...

# """
#         st.session_state.messages = [
#             {"role": "assistant", "content": "🔥 ¡Hola! Soy Totoro, tu asistente de escritura. ¿Qué historia vamos a crear hoy?"}
#         ]
#         st.session_state.pending_suggestion = None
#         st.rerun()
import streamlit as st
import pandas as pd
import random
import time
import webbrowser
import sys
import threading
import re

st.set_page_config(page_title="Bot SENATI Iquitos", page_icon="🤖", layout="centered")

# ============================================
# CSS para scroll automático al final del chat
# ============================================
st.markdown("""
<style>
    /* Forzar scroll al final del chat */
    .stChatMessages {
        scroll-behavior: smooth;
    }
    /* Estilo para los mensajes */
    .stChatMessage {
        animation: fadeIn 0.3s ease-in-out;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
<script>
    // Auto-scroll al final del chat
    window.addEventListener('load', function() {
        const chatContainer = document.querySelector('.stChatMessages');
        if (chatContainer) {
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }
    });
</script>
""", unsafe_allow_html=True)

# ============================================
# CARGAR BASE DE DATOS DESDE CSV
# ============================================


def cargar_conocimiento():
    try:
        df = pd.read_csv("senati_knowledge_base.csv", encoding='utf-8-sig')
        conocimiento = {}
        for _, row in df.iterrows():
            pregunta_limpia = limpiar_texto(str(row['Question']))
            conocimiento[pregunta_limpia] = row['Answer']
        return conocimiento
    except FileNotFoundError:
        st.error("❌ No se encuentra el archivo 'senati_knowledge_base.csv'")
        return {}
    except Exception as e:
        st.error(f"❌ Error al cargar CSV: {e}")
        return {}

def limpiar_texto(texto):
    texto = texto.lower().strip()
    texto = re.sub(r'[¿?¡!.,;:()\[\]{}"\'`]', '', texto)
    texto = re.sub(r'á', 'a', texto)
    texto = re.sub(r'é', 'e', texto)
    texto = re.sub(r'í', 'i', texto)
    texto = re.sub(r'ó', 'o', texto)
    texto = re.sub(r'ú', 'u', texto)
    return texto

def buscar_respuesta(pregunta, conocimiento):
    pregunta_limpia = limpiar_texto(pregunta)
    
    # 1. Búsqueda exacta
    if pregunta_limpia in conocimiento:
        return conocimiento[pregunta_limpia]
    
    # 2. Búsqueda por palabras clave
    palabras = pregunta_limpia.split()
    mejor_coincidencia = None
    max_coincidencias = 0
    
    for key in conocimiento.keys():
        coincidencias = sum(1 for p in palabras if p in key)
        if coincidencias > max_coincidencias and coincidencias > 0:
            max_coincidencias = coincidencias
            mejor_coincidencia = key
    
    if mejor_coincidencia:
        return conocimiento[mejor_coincidencia]
    
    # 3. Respuestas para preguntas casuales
    palabras_casuales = ["perro", "gato", "cerveza", "fiesta", "broma", "chiste", "xd", "jajaja", "lol", "borrar", "eliminar", "wey", "pendejo", "webon", "huevon"]
    for p in palabras_casuales:
        if p in pregunta_limpia:
            return f"🌐 Entiendo que pueda tener dudas casuales, pero soy el asistente de SENATI Iquitos. ¿Necesita información sobre carreras, matrículas o requisitos? Con gusto le ayudo con temas relacionados a nuestra institución."
    
    # 4. Respuesta por defecto útil
    return f"📚 No tengo información específica sobre '{pregunta}'. Soy el asistente de SENATI Iquitos y puedo ayudarle con: carreras disponibles, proceso de matrícula, requisitos de ingreso, horarios de atención, ubicación de nuestra sede, becas y convenios empresariales. ¿Sobre qué tema desea consultar?"

# ============================================
# INTERFAZ
# ============================================
st.title("🤖 Asistente Virtual SENATI Iquitos")
st.caption("Oficial | Sede Pampa Chica")
st.divider()

# Cargar conocimiento
conocimiento = cargar_conocimiento()

if not conocimiento:
    st.stop()

# Inicializar historial
if "mensajes" not in st.session_state:
    st.session_state.mensajes = [
        {"rol": "assistant", "contenido": f"🏫 ¡Bienvenido! Tengo {len(conocimiento)} temas en mi base de datos. ¿En qué puedo ayudarle hoy?"}
    ]

# Contenedor para los mensajes (esto mantiene el scroll abajo)
chat_container = st.container()

with chat_container:
    for msg in st.session_state.mensajes:
        with st.chat_message(msg["rol"]):
            st.markdown(msg["contenido"])

# ============================================
# SUGERENCIAS ÚTILES
# ============================================
st.markdown("### 💡 Consultas rápidas:")
preguntas_utiles = [
    "📝 ¿Cómo me matriculo?",
    "🔧 ¿Qué carreras hay?",
    "📍 ¿Dónde están ubicados?",
    "⏰ Horario de atención",
    "💰 ¿Hay becas?",
    "📄 ¿Qué requisitos piden?",
    "💼 ¿Hay bolsa de trabajo?",
    "🤝 ¿Tienen convenios?",
]

cols = st.columns(4)
pregunta_click = None

for i, pregunta in enumerate(preguntas_utiles):
    with cols[i % 4]:
        if st.button(pregunta, key=f"sug_{i}", use_container_width=True):
            pregunta_click = pregunta.replace("📝 ", "").replace("🔧 ", "").replace("📍 ", "").replace("⏰ ", "").replace("💰 ", "").replace("📄 ", "").replace("💼 ", "").replace("🤝 ", "")

# Input manual (siempre visible abajo)
pregunta_input = st.chat_input("✏️ Escriba su consulta aquí...")
pregunta_final = pregunta_click or pregunta_input

if pregunta_final:
    # Agregar pregunta
    st.session_state.mensajes.append({"rol": "user", "contenido": pregunta_final})
    
    # Buscar respuesta
    respuesta = buscar_respuesta(pregunta_final, conocimiento)
    st.session_state.mensajes.append({"rol": "assistant", "contenido": respuesta})
    
    # Recargar para mostrar los nuevos mensajes
    st.rerun()