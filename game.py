import random
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

points = 0
lives = 3
translator = Translator()

words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

# Solicitamos la dificultad hasta que sea válida
difficulty = ""
while difficulty not in words_by_level:
    difficulty = input("Escoge una dificultad (facil, medio o dificil): ").strip().lower()
    if difficulty not in words_by_level:
        print("Dificultad no válida. Inténtalo de nuevo.")

print(f"\n--- ¡Empieza el juego! Tienes {lives} vidas ---")

# El bucle debe ejecutarse mientras se tengan vidas (lives > 0)
while lives > 0:
    wordchosen = words_by_level[difficulty]
    word = random.choice(wordchosen)
    
    # Obtenemos la traducción correcta en inglés
    translated = translator.translate(word, dest="en")
    target_word = translated.text.lower()
    
    print(f"\nTu palabra es '{word}'. ¡Dila en inglés!")
    print("Grabando durante 5 segundos...")
    
    # Grabación de audio
    samplerate = 44100
    duration = 5  # segundos
    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype="int16")
    sd.wait()
    
    wav.write("output.wav", samplerate, recording)
    print("Grabación completa, analizando audio...")

    # Reconocimiento de voz
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            
        text = recognizer.recognize_google(audio, language="en-US").lower()
        print(f"Dijiste: {text}")
        print(f"Traducción esperada: {target_word}")
        
        # Comparación de la palabra pronunciada con la traducción correcta
        if text == target_word:
            points += 1
            print(f"¡Correcto! Puntos actuales: {points}")
        else:
            lives -= 1
            print(f"Incorrecto. Te quedan {lives} vidas.")

    except sr.UnknownValueError:
        lives -= 1
        print(f"No se pudo entender el audio. Perdiste una vida. Te quedan {lives} vidas.")
    except sr.RequestError as e:
        print(f"Error al conectar con el servicio de reconocimiento: {e}")

print(f"\n¡Juego terminado! Te quedaste sin vidas. Obtuviste {points} puntos.")