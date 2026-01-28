import streamlit as st
import requests
import urllib.parse
import io
import time

# --- CONFIGURAÇÃO DA IDENTIDADE VISUAL ---
st.set_page_config(page_title="Mente Enigma", page_icon="🧠", layout="centered")

# --- CSS PARA DARK MODE MILITAR ---
st.markdown("""
    <style>
    .stApp { background-color: #0b0d0e; color: #d1d1d1; }
    h1, h2, h3 { color: #4b5320 !important; font-family: 'Courier New', Courier, monospace; font-weight: bold; }
    .stButton>button { background-color: #4b5320 !important; color: #ffffff !important; border-radius: 5px; font-weight: bold; width: 100%; }
    .stTextInput>div>div>input, .stSelectbox>div>div>div { background-color: #1a1c1e !important; color: #ffffff !important; border: 1px solid #4b5320 !important; }
    .stAlert { background-color: #1a1c1e !important; border: 1px solid #4b5320 !important; color: #d1d1d1 !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("🧠 Mente Enigma")
st.caption("Central de Inteligência e Estratégia Tática")

# Interface de Entrada
rede = st.selectbox("Canal de Transmissão:", ["LinkedIn", "Instagram", "WhatsApp"])
estilo = st.selectbox("Estilo da Arte:", ["Histórico Realista", "Cinemático", "Estratégico", "Documentário"])
tema = st.text_input("Assunto da Missão:", placeholder="Ex: A quebra da Enigma em Bletchley Park...")

if st.button("⚡ INICIAR OPERAÇÃO"):
    if tema:
        progresso = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progresso.progress(i + 1)

        # --- PARTE 1: TEXTO ---
        with st.spinner("✍️ Redigindo postagem principal..."):
            try:
                comando = f"Escreva um post para {rede} sobre {tema}. Seja informativo e profissional."
                res_texto = requests.get(f"https://text.pollinations.ai/{urllib.parse.quote(comando)}")
                post_final = res_texto.text
                st.subheader("📝 Transmissão Decifrada")
                st.info(post_final)
                st.download_button("📥 Baixar Texto", post_final, file_name="post.txt")
            except:
                st.error("Erro no texto.")

        st.divider()

        # --- PARTE 2: RELATÓRIO DE INTELIGÊNCIA TÁTICA (NOVO!) ---
        with st.spinner("🕵️ Analisando hashtags e horários táticos..."):
            try:
                # Pedimos à IA uma análise técnica separada
                analise_cmd = f"Baseado no tema {tema}, sugira 5 hashtags virais para {rede}, o melhor horário para postar hoje e uma frase de Call to Action para gerar comentários."
                res_analise = requests.get(f"https://text.pollinations.ai/{urllib.parse.quote(analise_cmd)}")
                
                st.subheader("🕵️ Relatório de Inteligência Tática")
                st.success(res_analise.text)
            except:
                st.warning("Não foi possível gerar a análise tática.")

        st.divider()

        # --- PARTE 3: IMAGEM ---
        with st.spinner("🎨 Gerando reconhecimento visual..."):
            try:
                prompt_arte = f"{estilo} of {tema}, high resolution, cinematic lighting"
                url_img = f"https://image.pollinations.ai/prompt/{urllib.parse.quote(prompt_arte)}?width=1024&height=1024&nologo=true"
                img_data = requests.get(url_img, timeout=30).content
                st.subheader("🖼️ Arte de Campo")
                st.image(io.BytesIO(img_data), use_container_width=True)
                st.download_button("🖼️ Baixar Imagem", img_data, file_name="imagem.jpg")
                st.balloons()
            except:
                st.error("Erro na imagem.")
    else:
        st.warning("Comandante, defina o alvo!")

st.markdown("---")
st.caption("© 2026 Mente Enigma - Unidade de Elite")