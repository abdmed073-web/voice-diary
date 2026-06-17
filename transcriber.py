import whisper
import os

def transcribe_audio(audio_path):
    """Transcribe un archivo de audio usando el modelo base de Whisper."""
    if not os.path.exists(audio_path):
        return "Error: El archivo de audio no existe."
    
    # Cargamos el modelo 'base' (es rápido y ligero)
    model = whisper.load_model("base")
    
    # Transcribimos
    result = model.transcribe(audio_path, fp16=False)
    return result["text"]