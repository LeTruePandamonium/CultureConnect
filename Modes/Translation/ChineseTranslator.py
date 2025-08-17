import sounddevice as sd
import numpy as np
import wave
import os
import json
import tempfile
import requests
import subprocess
import platform
import pyttsx3
import time
from vosk import Model, KaldiRecognizer
from googletrans import Translator
from pypinyin import lazy_pinyin

# Get the absolute path to the script's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# OS Detection
IS_WINDOWS = platform.system() == "Windows"

# pyttsx3 Initialization
engine = pyttsx3.init()

# Vosk Filipino Model
MODEL_PATH = os.path.join(BASE_DIR, "Vosk", "Filipino", "vosk-model-tl-ph-generic-0.6")
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Vosk model not found at {MODEL_PATH}")
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)

# Translation Config
SOURCE_LANG = "tl"
TARGET_LANG = "zh-CN"
translator = Translator()

def check_internet():
    try:
        requests.get("http://www.google.com", timeout=3)
        return True
    except requests.exceptions.RequestException:
        return False

def set_chinese_voice():
    found = False
    for voice in engine.getProperty('voices'):
        if "zh" in voice.id.lower() or "chinese" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            found = True
            break
    if not found:
        print("⚠️ Chinese voice not found. Using default voice.")

def speak_text(text):
    print(f"🔈 Speaking Chinese (Mandarin): {text}")
    try:
        subprocess.run(["espeak-ng", "-v", "cmn", "-s", "130", text])
    except FileNotFoundError:
        print("❌ espeak-ng not found. Please install espeak-ng to enable Chinese TTS.")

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
            data={"q": text, "source": SOURCE_LANG, "target": "zh", "format": "text"}
        )
        if response.status_code == 200:
            return response.json().get("translatedText", "").strip()
        else:
            return f"⚠️ Translation error: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"❌ Translation failed: {e}"

def romanize_translation(text):
    return " ".join(lazy_pinyin(text))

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
            print(f"🌐 Chinese Translation: {translated_text}")
            print(f"🔊 Pinyin: {romanized_text}")
            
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