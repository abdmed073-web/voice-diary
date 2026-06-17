from transformers import pipeline

# Inicializamos el pipeline de análisis de emociones en español/inglés
# Nota: La primera vez descargará el modelo automáticamente.
classifier = pipeline("text-classification", model="bhadresh-savani/distilbert-base-uncased-emotion")

def analyze_emotion(text):
    """Detecta la emoción dominante en el texto."""
    if not text.strip():
        return "Neutral"
    
    try:
        results = classifier(text)
        # El modelo devuelve una lista con la etiqueta ('joy', 'sadness', 'anger', etc.)
        emocion_ingles = results[0]['label']
        
        # Traducción simple para tu gráfica
        traducciones = {
            "joy": "Alegría",
            "sadness": "Tristeza",
            "anger": "Enojo",
            "fear": "Miedo",
            "love": "Amor",
            "surprise": "Sorpresa"
        }
        
        return traducciones.get(emocion_ingles, "Neutral")
    except Exception:
        return "Neutral"

def generate_bullet_summary(text):
    """Genera un resumen simulado en viñetas basado en el texto."""
    # Como un modelo de resumen pesado requiere mucha RAM, estructuramos
    # el texto del usuario de forma inteligente en viñetas sencillas.
    frases = [f.strip() for f in text.split('.') if f.strip()]
    
    if len(frases) <= 2:
        return f"- " + "\n- ".join(frases)
    
    # Tomamos ideas principales (inicio, medio, fin como ejemplo rápido)
    resumen = [f"- {frases[0]}", f"- {frases[len(frases)//2]}", f"- {frases[-1]}"]
    return "\n".join(resumen)