import streamlit as str
import pandas as pd
import matplotlib.pyplot as plt
from database import init_db, save_entry, get_all_entries
from transcriber import transcribe_audio
from sentiment import analyze_emotion, generate_bullet_summary
import os

# Inicializar la base de datos
init_db()

str.set_page_config(page_title="Diario de Voz Inteligente", page_icon="🎙️", layout="wide")

str.title("🎙️ Diario de Voz Inteligente")
str.write("Graba tu día, analiza tus emociones y haz un seguimiento de tu evolución.")

# Creamos pestañas en la interfaz
tab1, tab2, tab3 = str.tabs(["📝 Nueva Entrada", "📖 Historial", "📊 Evolución Emocional"])

with tab1:
    str.header("Graba o sube tu audio")
    
    # Opción para subir un archivo de audio (más estable en navegadores)
    uploaded_file = str.file_uploader("Sube un archivo de audio (.wav o .mp3)", type=["wav", "mp3"])
    
    if uploaded_file is not None:
        # Guardar archivo temporalmente
        with open("temp_audio.wav", "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        str.audio("temp_audio.wav")
        
        if str.button("Procesar Diario de Hoy"):
            with str.spinner("Transcribiendo tu audio con Whisper..."):
                texto_transcrito = transcribe_audio("temp_audio.wav")
            
            with str.spinner("Analizando tus emociones..."):
                emocion = analyze_emotion(texto_transcrito)
                resumen = generate_bullet_summary(texto_transcrito)
            
            # Guardar en SQLite
            save_entry(texto_transcrito, emocion, resumen)
            
            str.success("¡Entrada procesada y guardada con éxito!")
            
            # Mostrar resultados en pantalla
            col1, col2 = str.columns(2)
            with col1:
                str.subheader("Transcripción Completa")
                str.write(texto_transcrito)
            with col2:
                str.subheader("Emoción Detectada")
                str.info(f"**{emocion}**")
                str.subheader("Resumen en Viñetas")
                str.write(resumen)
                
            # Eliminar archivo temporal
            if os.path.exists("temp_audio.wav"):
                os.remove("temp_audio.wav")

with tab2:
    str.header("📖 Tus memorias pasadas")
    entradas = get_all_entries()
    
    if not entradas:
        str.warning("Aún no tienes entradas en tu diario.")
    for fecha, texto, emocion, resumen in entradas:
        with str.expander(f"📅 {fecha} — Sentimiento: {emocion}"):
            str.write(f"**Resumen:**\n{resumen}")
            str.write(f"**Texto completo:**\n{texto}")

with tab3:
    str.header("📊 Tu evolución a lo largo del tiempo")
    entradas = get_all_entries()
    
    if len(entradas) < 2:
        str.info("Necesitas al menos 2 entradas para ver gráficos de evolución.")
    else:
        # Convertir a DataFrame de Pandas para graficar
        df = pd.DataFrame(entradas, columns=["Fecha", "Texto", "Emoción", "Resumen"])
        
        # Conteo de emociones
        conteo_emociones = df["Emoción"].value_counts()
        
        col1, col2 = str.columns(2)
        with col1:
            str.subheader("Distribución de Emociones")
            fig, ax = plt.subplots()
            conteo_emociones.plot(kind="pie", autopct='%1.1f%%', ax=ax, colors=['#ff9999','#6bbf73','#6ca0dc','#ffd166'])
            ax.set_ylabel('')
            str.pyplot(fig)
            
        with col2:
            str.subheader("Historial de Estados de Ánimo")
            str.dataframe(df[["Fecha", "Emoción"]])