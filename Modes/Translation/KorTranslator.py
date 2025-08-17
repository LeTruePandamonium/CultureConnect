import subprocess
import os
import sounddevice as sd
import numpy as np
import wave
import requests
import json
import time
from vosk import Model, KaldiRecognizer
import pyttsx3
from korean_romanizer.romanizer import Romanizer
from googletrans import Translator

# Get the absolute path to the script's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load Vosk model for Filipino speech recognition
MODEL_PATH = os.path.join(BASE_DIR, "Vosk", "Filipino", "vosk-model-tl-ph-generic-0.6")
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Vosk model not found at {MODEL_PATH}")

model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)

# Translation Config
SOURCE_LANG = "tl"  # Filipino
TARGET_LANG = "ko"  # Korean
translator = Translator()

# Initialize pyttsx3
engine = pyttsx3.init()

def check_internet():
    try:
        requests.get("http://www.google.com", timeout=3)
        return True
    except requests.exceptions.RequestException:
        return False

def set_korean_voice():
    engine = pyttsx3.init()  # Reinitialize to ensure clean state
    voices = engine.getProperty('voices')
    
    # More comprehensive voice search
    korean_voices = [
        voice for voice in voices 
        if any(kw in voice.id.lower() or kw in voice.name.lower() 
               for kw in ["ko", "korean", "kr"])
    ]
    
    if korean_voices:
        engine.setProperty('voice', korean_voices[0].id)
        print(f"✅ Using Korean voice: {korean_voices[0].name}")
    else:
        print("⚠️ Korean voice not found. Using default voice.")
    
    return engine  # Return the engine instance

def speak_text(text):
    if not text or not text.strip():
        return
    
    print(f"🔊 Speaking: {text}")
    
    try:
        engine = set_korean_voice()  # Get fresh engine instance
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)
        
        # Ensure proper event loop handling
        engine.say(text)
        engine.runAndWait()
        
        # More substantial delay after speaking
        time.sleep(1.5)
        
    except Exception as e:
        print(f"⚠️ TTS Error: {str(e)}")
        # Attempt recovery
        try:
            engine.endLoop()
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except:
            print("❌ Failed to recover TTS engine")


def record_audio(duration=5, samplerate=16000):
    print("🎙 Recording... Speak in Filipino.")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype=np.int16)
    sd.wait()
    print("✅ Recording complete.")
    return audio

def transcribe_audio(audio_data, samplerate=16000):
    temp_wav = os.path.join(BASE_DIR, "temp.wav")
    with wave.open(temp_wav, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(samplerate)
        wf.writeframes(audio_data.tobytes())

    results = []
    with wave.open(temp_wav, 'rb') as wf:
        while True:
            data = wf.readframes(4000)
            if not data:
                break
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                results.append(result.get("text", ""))
    final_result = json.loads(recognizer.FinalResult())
    results.append(final_result.get("text", ""))

    return " ".join(results).strip()

def translate_text(text):
    print(f"📝 Filipino Transcription: {text}")
    if check_internet():
        try:
            translated = translator.translate(text, src=SOURCE_LANG, dest=TARGET_LANG)
            return translated.text.strip()
        except Exception as e:
            print(f"⚠️ Google Translate error: {e} — using LibreTranslate.")

    try:
        response = requests.post(
            "http://localhost:5000/translate",
            data={"q": text, "source": SOURCE_LANG, "target": TARGET_LANG, "format": "text"}
        )
        if response.status_code == 200:
            return response.json().get("translatedText", "").strip()
        else:
            return f"⚠️ Translation error: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"❌ Translation failed: {e}"

def romanize_translation(text):
    return Romanizer(text).romanize()

def get_translation_data():
    """Retrieve transcription, translation, and romanized text."""
    audio_data = record_audio(duration=5)
    transcription = transcribe_audio(audio_data)
    
    if transcription:
        print(f"📝 Filipino Transcription: {transcription}")
        translated_text = translate_text(transcription)
        romanized_text = romanize_translation(translated_text)
        return transcription, translated_text, romanized_text
    return None, None, None

def continuous_translation():
    output_path = os.path.join(BASE_DIR, "translation_data.json")
    
    while True:
        transcription, translated_text, romanized_text = get_translation_data()
        if transcription and translated_text:
            print(f"🌐 Korean Translation: {translated_text}")
            print(f"🔊 Romanized: {romanized_text}")
            
            # Save to JSON file
            with open(output_path, "w") as f:
                json.dump({
                    "transcription": transcription,
                    "translated_text": translated_text,
                    "romanized_text": romanized_text
                }, f)
            
            speak_text(translated_text)
        
        time.sleep(2)

if __name__ == "__main__":
    continuous_translation()