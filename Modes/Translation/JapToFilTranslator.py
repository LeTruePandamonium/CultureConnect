import sounddevice as sd
import numpy as np
import wave
import os
import json
import tempfile
import requests
import subprocess
import platform
from gtts import gTTS
import io
from pydub import AudioSegment
import time
from vosk import Model, KaldiRecognizer
from googletrans import Translator
from pypinyin import lazy_pinyin

# Get the absolute path to the script's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# OS Detection
IS_WINDOWS = platform.system() == "Windows"

# Vosk Japanese Model
MODEL_PATH = os.path.join(BASE_DIR, "Vosk", "Japanese", "vosk-model-ja-0.22")
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Vosk model not found at {MODEL_PATH}")
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)

# Translation Config
SOURCE_LANG = "ja"
TARGET_LANG = "tl"
translator = Translator()

def check_internet():
    try:
        requests.get("http://www.google.com", timeout=3)
        return True
    except requests.exceptions.RequestException:
        return False

def speak_text(text):
    print(f"🔈 Speaking Filipino: {text}")
    tts = gTTS(text=text, lang="tl")
    audio_bytes = io.BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)

    audio = AudioSegment.from_file(audio_bytes, format="mp3")
    audio = audio.set_frame_rate(16000).set_channels(1)
    samples = np.array(audio.get_array_of_samples(), dtype=np.int16)
    sd.play(samples, samplerate=16000)
    sd.wait()

def record_audio(duration=5, samplerate=16000):
    print("🎙 Recording... Speak in Japanese.")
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
    print(f"📝 Japanese Transcription: {text}")
    if check_internet():
        try:
            translated = translator.translate(text, src=SOURCE_LANG, dest=TARGET_LANG)
            return translated.text.strip()
        except Exception as e:
            print(f"⚠️ Google Translate error: {e} — using LibreTranslate.")

    try:
        response = requests.post(
            "http://localhost:5000/translate",
            data={"q": text, "source": SOURCE_LANG, "target": "tl", "format": "text"}
        )
        if response.status_code == 200:
            return response.json().get("translatedText", "").strip()
        else:
            return f"⚠️ Translation error: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"❌ Translation failed: {e}"


def get_translation_data():
    """Retrieve transcription, translation, and romanized text."""
    audio_data = record_audio(duration=5)
    transcription = transcribe_audio(audio_data)
    
    if transcription:
        print(f"📝 Japanese Transcription: {transcription}")
        translated_text = translate_text(transcription)
        return transcription, translated_text
    return None, None

def continuous_translation():
    output_path = os.path.join(BASE_DIR, "translation_data.json")
    
    while True:
        transcription, translated_text = get_translation_data()
        if transcription and translated_text:
            print(f"Filipino Translation: {translated_text}")
            
            # Save to JSON file
            with open(output_path, "w") as f:
                json.dump({
                    "transcription": transcription,
                    "translated_text": translated_text
                }, f)
            
            speak_text(translated_text)
        
        time.sleep(2)

if __name__ == "__main__":
    continuous_translation()