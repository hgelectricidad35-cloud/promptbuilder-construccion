import streamlit as st
import random

# Configuración de la página
st.set_page_config(page_title="PromptBuilder Construcción", page_icon="🏗️", layout="centered")
st.title("🏗️ PromptBuilder para Construcción & Arquitectura")
st.markdown("Describe tu proyecto y obtén prompts profesionales para generar imágenes en Midjourney, DALL-E o Bing Image Creator.")

# Sistema de límites gratuitos (MVP)
if "uses" not in st.session_state:
    st.session_state.uses = 0

MAX_FREE = 3

# Interfaz
proyecto = st.text_input("📝 Describe tu proyecto (ej: 'cocina moderna de 4x3m con iluminación natural y mármol')", key="proyecto_input")

col1, col2 = st.columns([3, 1])
with col1:
    generar = st.button("✨ Generar Prompt", type="primary", disabled=st.session_state.uses >= MAX_FREE and not st.session_state.get("paid", False))
with col2:
    st.metric("Usos gratis:", f"{max(0, MAX_FREE - st.session_state.uses)}/{MAX_FREE}")

if generar and proyecto.strip():
    # Lógica de generación (plantilla optimizada, $0 costo)
    estilos = ["fotorealista", "minimalista", "industrial", "nórdico", "art déco"]
    iluminaciones = ["luz natural dorada", "iluminación LED cálida", "contrastes dramáticos", "difusa y suave"]
    
    prompt = f"Professional architectural photograph of {proyecto.strip()}, {random.choice(estilos)} style, {random.choice(iluminaciones)}, 8k resolution, photorealistic details, interior design magazine quality, --ar 16:9 --v 6"
    
    st.success("✅ Prompt generado:")
    st.code(prompt, language="text")
    st.info("💡 Copia y pega en Midjourney, DALL-E 3 o Bing Image Creator.")
    
    if not st.session_state.get("paid", False):
        st.session_state.uses += 1

# Paywall
if st.session_state.uses >= MAX_FREE and not st.session_state.get("paid", False):
    st.warning("🔒 Has alcanzado el límite gratuito de 3 prompts.")
    st.markdown("### 💳 Desbloquea acceso ilimitado por $5 USD (pago único)")
    st.markdown("👉 [**Pagar y desbloquear ahora**](https://buy.stripe.com/test_tu_enlace) *")
    st.caption("* Reemplaza con tu enlace real de pago en el Paso 3.")