import time
from korean_romanizer.romanizer import Romanizer  # For Korean Romanization

# Language and Category Data for Korean Colors with Filipino
CATEGORIES_KOREAN = {
    "Colors": {
        "Filipino": [
            "Pula", "Berde", "Asul", "Dilaw", "Itim", "Kahel", "Lila", "Puting", "Gintong", "Silver"
        ],
        "Korean": [
            "빨강", "초록", "파랑", "노랑", "검정", "주황", "보라", "하양", "금", "은"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Korean":
        return Romanizer(text).romanize()  # Convert Korean to Romanized form
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Colors in Korean and Filipino...")
    
    category = CATEGORIES_KOREAN["Colors"]
    lang_name = "Korean"
    
    print(f"Category: Colors, Learning: {lang_name}")
    
    filipino_colors = category['Filipino']
    korean_colors = category['Korean']
    
    for filipino_item, korean_item in zip(filipino_colors, korean_colors):
        romanized_item = romanize_text(korean_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Korean: {korean_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
