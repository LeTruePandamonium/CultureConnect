import time
import pykakasi  # For Japanese Romanization

# Initialize Kakasi for Japanese Romanization
kakasi = pykakasi.kakasi()
kakasi.setMode("H", "a")  # Hiragana to Romaji
kakasi.setMode("K", "a")  # Katakana to Romaji
kakasi.setMode("J", "a")  # Kanji to Romaji
converter = kakasi.getConverter()

# Language and Category Data for Japanese Animals with Filipino
CATEGORIES_JAPANESE = {
    "Animals": {
        "Filipino": [
            "Aso", "Pusa", "Ibon", "Isda", "Kabayo", "Pato", "Tigre", "Leopardo", "Elepante", "Girafa", 
            "Kangaroo", "Zebra", "Unggoy", "Leon", "Pating"
        ],
        "Japanese": [
            "犬", "猫", "鳥", "魚", "馬", "鴨", "虎", "豹", "象", "キリン", 
            "カンガルー", "シマウマ", "猿", "ライオン", "サメ"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Japanese":
        return converter.do(text)  # Convert Japanese to Romaji
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Animals in Japanese and Filipino...")
    
    category = CATEGORIES_JAPANESE["Animals"]
    lang_name = "Japanese"
    
    print(f"Category: Animals, Learning: {lang_name}")
    
    filipino_animals = category['Filipino']
    japanese_animals = category['Japanese']
    
    for filipino_item, japanese_item in zip(filipino_animals, japanese_animals):
        romanized_item = romanize_text(japanese_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Japanese: {japanese_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
