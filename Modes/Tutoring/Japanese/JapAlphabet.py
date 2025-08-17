import time
import pykakasi  # For Japanese Romanization

# Initialize Kakasi for Japanese Romanization
kakasi = pykakasi.kakasi()
kakasi.setMode("H", "a")  # Hiragana to Romaji
kakasi.setMode("K", "a")  # Katakana to Romaji
kakasi.setMode("J", "a")  # Kanji to Romaji
converter = kakasi.getConverter()

# Language and Category Data for Japanese Alphabet
CATEGORIES_JAPANESE = {
    "Alphabet": {
        "Japanese": [
            "あ", "い", "う", "え", "お",  # 5 basic vowels
            "か", "き", "く", "け", "こ",  # 5 consonants: K
            "さ", "し", "す", "せ", "そ",  # 5 consonants: S
            "た", "ち", "つ", "て", "と",  # 5 consonants: T
            "な", "に", "ぬ", "ね", "の",  # 5 consonants: N
            "は", "ひ", "ふ", "へ", "ほ",  # 5 consonants: H
            "ま", "み", "む", "め", "も",  # 5 consonants: M
            "や", "ゆ", "よ",             # 3 consonants: Y
            "ら", "り", "る", "れ", "ろ",  # 5 consonants: R
            "わ", "を", "ん"              # 3 consonants: W + N
        ]
    }
}

# Romanization function for Japanese
def romanize_text(text):
    return converter.do(text)  # Convert Japanese to Romaji

def main():
    print("Learning Japanese Alphabet...")

    category = CATEGORIES_JAPANESE["Alphabet"]
    japanese_alphabets = category["Japanese"]

    for lang_item in japanese_alphabets:
        romanized_item = romanize_text(lang_item)
        print(f"Japanese: {lang_item} | Romanized: {romanized_item}")
        time.sleep(2)  # 2-second delay before showing the next item

if __name__ == "__main__":
    main()
