import streamlit as st
import agent
import os
import tempfile
from typing import List
from st_social_media_links import SocialMediaIcons

# --- Page Configuration ---
st.set_page_config(
    page_title="RAG Profesional con Gemini",
    page_icon="🧠",
    layout="wide",
)

# --- Styling ---
st.markdown("""
<style>
    /* Main app background */
    .stApp {
        background-color: #f5f5f5;
    }
    /* Sidebar style */
    .css-1d391kg {
        background-color: #ffffff;
        border-right: 1px solid #e0e0e0;
    }
    /* Chat message style */
    .stChatMessage {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    /* Title style */
    .title {
        font-family: 'Poppins', sans-serif;
        color: #1A237E; /* Indigo */
        text-align: center;
        padding-top: 1rem;
    }
    /* Subheader style */
    .subheader {
        font-family: 'Poppins', sans-serif;
        color: #546E7A; /* Blue Grey */
        text-align: center;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "store_name" not in st.session_state:
    st.session_state.store_name = None
if "uploaded_file_names" not in st.session_state:
    st.session_state.uploaded_file_names = []

# --- Sidebar for File Upload ---
with st.sidebar:
    st.header("📚 Base de Conocimiento")
    st.markdown(
        "Carga los documentos que el asistente procesara y usara como base de conocimiento para su sesion y respuestas.")
    
    uploaded_files = st.file_uploader(
        "Sube tus documentos",
        type=['pdf', 'txt', 'docx', 'md'],
        accept_multiple_files=True,
        label_visibility="collapsed"
    )

    if st.button("Procesar Archivos", use_container_width=True, type="primary"):
        if uploaded_files:
            with st.spinner("Procesando archivos... Esto puede tardar unos minutos."):
                temp_dir = tempfile.mkdtemp()
                st.session_state.uploaded_file_names = []
                
                # Create a new store for this session
                st.session_state.store_name = agent.create_file_search_store(
                    display_name=f"store_{os.path.basename(temp_dir)}"
                ).name

                # Upload each file
                for uploaded_file in uploaded_files:
                    temp_path = os.path.join(temp_dir, uploaded_file.name)
                    with open(temp_path, "wb") as f:
                        f.write(uploaded_file.getvalue())
                    
                    agent.upload_file_to_store(
                        file_path=temp_path,
                        store_name=st.session_state.store_name,
                        display_name=uploaded_file.name
                    )
                    st.session_state.uploaded_file_names.append(uploaded_file.name)

            st.success(f"{len(st.session_state.uploaded_file_names)} archivo(s) procesados y listos!")
            st.rerun() # Rerun to update the UI
        else:
            st.warning("Por favor, sube al menos un archivo.")

    if st.session_state.uploaded_file_names:
        st.markdown("---")
        st.subheader("Archivos Cargados:")
        for name in st.session_state.uploaded_file_names:
            st.info(f"📄 {name}")


# --- Main Chat Interface ---
st.markdown('<h1 class="title">Asistente RAG Profesional</h1>', unsafe_allow_html=True)
st.markdown('<p class="subheader">Interactúa con tus documentos a través de una conversación inteligente.</p>', unsafe_allow_html=True)


# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Main interaction logic
if st.session_state.store_name:
    if prompt := st.chat_input("Haz una pregunta sobre tus documentos..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)

        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            with st.spinner("Pensando..."):
                try:
                    response = agent.search_file_store(
                        query=prompt,
                        store_names=[st.session_state.store_name]
                    )
                    response_text = response.text
                except Exception as e:
                    response_text = f"Lo siento, ocurrió un error: {e}"
                
                st.markdown(response_text)
                st.session_state.messages.append({"role": "assistant", "content": response_text})
else:
    st.info("👋 ¡Bienvenido! Por favor, sube uno o más documentos en la barra lateral para comenzar.")

# Pie de página con información del desarrollador y logos de redes sociales
st.markdown("""
---
**Desarrollador:** Edwin Quintero Alzate<br>
**Email:** egqa1975@gmail.com<br>
""", unsafe_allow_html=True)

social_media_links = [
    "https://www.facebook.com/edwin.quinteroalzate",
    "https://www.linkedin.com/in/edwinquintero0329/",
    "https://github.com/Edwin1719"]

social_media_icons = SocialMediaIcons(social_media_links)
social_media_icons.render()