import time
import pykakasi  # For Japanese Romanization

# Initialize Kakasi for Japanese Romanization
kakasi = pykakasi.kakasi()
kakasi.setMode("H", "a")  # Hiragana to Romaji
kakasi.setMode("K", "a")  # Katakana to Romaji
kakasi.setMode("J", "a")  # Kanji to Romaji
converter = kakasi.getConverter()

# Language and Category Data for Japanese Shapes with Filipino
CATEGORIES_JAPANESE = {
    "Shapes": {
        "Filipino": [
            "Bilog", "Parihaba", "Tatsulok", "Obalo", "Puso", "Heksa", "Octagon", "Penta", "Star", "Trapezoid"
        ],
        "Japanese": [
            "円", "長方形", "三角形", "楕円", "ハート", "六角形", "八角形", "五角形", "星形", "台形"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Japanese":
        return converter.do(text)  # Convert Japanese to Romaji
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Shapes in Japanese and Filipino...")
    
    category = CATEGORIES_JAPANESE["Shapes"]
    lang_name = "Japanese"
    
    print(f"Category: Shapes, Learning: {lang_name}")
    
    filipino_shapes = category['Filipino']
    japanese_shapes = category['Japanese']
    
    for filipino_item, japanese_item in zip(filipino_shapes, japanese_shapes):
        romanized_item = romanize_text(japanese_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Japanese: {japanese_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
