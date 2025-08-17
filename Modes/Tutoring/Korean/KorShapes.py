import time
from korean_romanizer.romanizer import Romanizer  # For Korean Romanization

# Language and Category Data for Korean Shapes with Filipino
CATEGORIES_KOREAN = {
    "Shapes": {
        "Filipino": [
            "Bilog", "Parihaba", "Tatsulok", "Obalo", "Puso", "Heksa", "Octagon", "Penta", "Star", "Trapezoid"
        ],
        "Korean": [
            "원", "직사각형", "삼각형", "타원형", "하트", "육각형", "팔각형", "오각형", "별 모양", "사다리꼴"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Korean":
        return Romanizer(text).romanize()  # Convert Korean to Romanized form
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Shapes in Korean and Filipino...")
    
    category = CATEGORIES_KOREAN["Shapes"]
    lang_name = "Korean"
    
    print(f"Category: Shapes, Learning: {lang_name}")
    
    filipino_shapes = category['Filipino']
    korean_shapes = category['Korean']
    
    for filipino_item, korean_item in zip(filipino_shapes, korean_shapes):
        romanized_item = romanize_text(korean_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Korean: {korean_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
