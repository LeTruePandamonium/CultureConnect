import time
import pykakasi  # For Japanese Romanization

# Initialize Kakasi for Japanese Romanization
kakasi = pykakasi.kakasi()
kakasi.setMode("H", "a")  # Hiragana to Romaji
kakasi.setMode("K", "a")  # Katakana to Romaji
kakasi.setMode("J", "a")  # Kanji to Romaji
converter = kakasi.getConverter()

# Language and Category Data for Japanese Colors with Filipino
CATEGORIES_JAPANESE = {
    "Colors": {
        "Filipino": [
            "Pula", "Berde", "Asul", "Dilaw", "Itim", "Kahel", "Lila", "Puting", "Gintong", "Silver"
        ],
        "Japanese": [
            "赤", "緑", "青", "黄色", "黒", "オレンジ", "紫", "白", "金", "銀"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Japanese":
        return converter.do(text)  # Convert Japanese to Romaji
    return text  # Default case

def translate_colors():
    category = CATEGORIES_JAPANESE["Colors"]
    lang_name = "Japanese"
    
    print(f"Category: Colors, Learning: {lang_name}")
    
    filipino_colors = category['Filipino']
    japanese_colors = category['Japanese']
    
    color_info = []
    for filipino_item, japanese_item in zip(filipino_colors, japanese_colors):
        romanized_item = romanize_text(japanese_item, lang_name)
        color_info.append((filipino_item, japanese_item, romanized_item))
        time.sleep(2)  # Delay of 2 seconds before showing the next item
    
    return color_info
