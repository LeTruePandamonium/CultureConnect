import time
from korean_romanizer.romanizer import Romanizer  # For Korean Romanization

# Language and Category Data for Korean Numbers with Filipino
CATEGORIES_KOREAN = {
    "Numbers": {
        "Filipino": [
            "Isa", "Dalawa", "Tatlo", "Apat", "Lima", "Anim", "Pito", "Walo", "Siyam", "Sampu"
        ],
        "Korean": [
            "일", "이", "삼", "사", "오", "육", "칠", "팔", "구", "십"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Korean":
        return Romanizer(text).romanize()  # Convert Korean to Romanized form
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Numbers in Korean and Filipino...")
    
    category = CATEGORIES_KOREAN["Numbers"]
    lang_name = "Korean"
    
    print(f"Category: Numbers, Learning: {lang_name}")
    
    filipino_numbers = category['Filipino']
    korean_numbers = category['Korean']
    
    for filipino_item, korean_item in zip(filipino_numbers, korean_numbers):
        romanized_item = romanize_text(korean_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Korean: {korean_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
