import time
import pykakasi  # For Japanese Romanization

# Initialize Kakasi for Japanese Romanization
kakasi = pykakasi.kakasi()
kakasi.setMode("H", "a")  # Hiragana to Romaji
kakasi.setMode("K", "a")  # Katakana to Romaji
kakasi.setMode("J", "a")  # Kanji to Romaji
converter = kakasi.getConverter()

# Language and Category Data for Japanese Numbers with Filipino
CATEGORIES_JAPANESE = {
    "Numbers": {
        "Filipino": [
            "Isa", "Dalawa", "Tatlo", "Apat", "Lima", "Anim", "Pito", "Walo", "Siyam", "Sampu"
        ],
        "Japanese": [
            "いち", "に", "さん", "し", "ご", "ろく", "しち", "はち", "きゅう", "じゅう"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Japanese":
        return converter.do(text)  # Convert Japanese to Romaji
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Numbers in Japanese and Filipino...")
    
    category = CATEGORIES_JAPANESE["Numbers"]
    lang_name = "Japanese"
    
    print(f"Category: Numbers, Learning: {lang_name}")
    
    filipino_numbers = category['Filipino']
    japanese_numbers = category['Japanese']
    
    for filipino_item, japanese_item in zip(filipino_numbers, japanese_numbers):
        romanized_item = romanize_text(japanese_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Japanese: {japanese_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
