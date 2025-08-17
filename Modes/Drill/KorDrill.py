import os
import random
import json
import wave
import requests
import numpy as np
import sounddevice as sd
import unicodedata
import io
import pyttsx3
from vosk import Model, KaldiRecognizer
from gtts import gTTS
from pydub import AudioSegment
from googletrans import Translator
from korean_romanizer.romanizer import Romanizer

# ===============================
# CONFIGURATION
# ===============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

VOSK_MODELS = {
    "ko": os.path.join(BASE_DIR, "Vosk", "Korean", "vosk-model-small-ko-0.22")
}

SOURCE_LANG = "tl"  # Filipino
OUTPUT_PATH = os.path.join(BASE_DIR, "..", "Drill", "drill_results.json")

translator = Translator()
engine = pyttsx3.init()

def normalize_text(text):
    return unicodedata.normalize("NFKC", text.strip().lower())

def translate_text(text, target_lang):
    try:
        translated = translator.translate(text, src=SOURCE_LANG, dest=target_lang)
        return translated.text.strip()
    except Exception as e:
        print("[!] Translation error:", e)
        return ""

def romanize_korean(text):
    try:
        return Romanizer(text).romanize()
    except Exception:
        return ""

def speak_text(text, lang, use_gtts=False):
    if not text:
        return
    if use_gtts:
        tts = gTTS(text=text, lang="tl")
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)

        audio = AudioSegment.from_file(audio_bytes, format="mp3")
        audio = audio.set_frame_rate(16000).set_channels(1)
        samples = np.array(audio.get_array_of_samples(), dtype=np.int16)
        sd.play(samples, samplerate=16000)
        sd.wait()
    else:
        for voice in engine.getProperty("voices"):
            if "korean" in voice.name.lower():
                engine.setProperty("voice", voice.id)
                break
        engine.setProperty("rate", 200)
        engine.say(text)
        engine.runAndWait()

def vosk_stt(audio_data, model):
    recognizer = KaldiRecognizer(model, 16000)

    wav_filename = "temp.wav"
    with wave.open(wav_filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(16000)
        wf.writeframes(audio_data.tobytes())

    with wave.open(wav_filename, 'rb') as wf:
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                return result.get("text", "").strip()

    final_result = json.loads(recognizer.FinalResult())
    return final_result.get("text", "").strip()

def record_audio():
    print("Recording... Speak clearly.")
    audio = sd.rec(int(5 * 16000), samplerate=16000, channels=1, dtype=np.int16)
    sd.wait()
    return audio

def save_drill_results(data):
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def run_drill():
    filename = os.path.join(BASE_DIR, "randword.txt")
    model_path = VOSK_MODELS["ko"]

    if not os.path.exists(model_path):
        print(f"[!] Vosk model not found at {model_path}")
        return

    model = Model(model_path)

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = list(set(file.read().splitlines()))
            if len(lines) < 5:
                print("[!] Not enough words in the file.")
                return
            selected_words = random.sample(lines, 5)
    except FileNotFoundError:
        print("[!] randword.txt not found.")
        return

    score = 0

    for i, chosen_text in enumerate(selected_words, start=1):
        print(f"\n[{i}/5] Filipino: {chosen_text}")
        speak_text(chosen_text, "tl", use_gtts=True)

        user_translation = vosk_stt(record_audio(), model)
        translated_text = translate_text(chosen_text, "ko")
        romanized = romanize_korean(translated_text)
        is_correct = normalize_text(user_translation) == normalize_text(translated_text)

        print("Your answer:", user_translation)
        print("Expected:", translated_text)
        print("Romanized:", romanized)

        if is_correct:
            print("✅ Correct!")
            score += 1
        else:
            print("❌ Incorrect.")

        drill_data = {
            "current_word": chosen_text,
            "user_input": user_translation,
            "translation": translated_text,
            "romanized": romanized,
            "is_correct": is_correct
        }

        save_drill_results(drill_data)

    final_data = {
        "final_score": score
    }
    save_drill_results(final_data)
    print(f"\nDrill complete! Your score: {score}/5")

if __name__ == "__main__":
    run_drill()
