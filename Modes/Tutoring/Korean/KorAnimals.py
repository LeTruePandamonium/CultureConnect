import time
from korean_romanizer.romanizer import Romanizer  # For Korean Romanization

# Language and Category Data for Korean Animals with Filipino
CATEGORIES_KOREAN = {
    "Animals": {
        "Filipino": [
            "Aso", "Pusa", "Ibon", "Isda", "Kabayo", "Pato", "Tigre", "Leopardo", "Elepante", "Girafa", 
            "Kangaroo", "Zebra", "Unggoy", "Leon", "Pating"
        ],
        "Korean": [
            "개", "고양이", "새", "물고기", "말", "오리", "호랑이", "표범", "코끼리", "기린", 
            "캥거루", "얼룩말", "원숭이", "사자", "상어"
        ]
    }
}

def romanize_text(text, lang):
    if lang == "Korean":
        return Romanizer(text).romanize()  # Convert Korean to Romanized form
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Animals in Korean and Filipino...")
    
    category = CATEGORIES_KOREAN["Animals"]
    lang_name = "Korean"
    
    print(f"Category: Animals, Learning: {lang_name}")
    
    filipino_animals = category['Filipino']
    korean_animals = category['Korean']
    
    for filipino_item, korean_item in zip(filipino_animals, korean_animals):
        romanized_item = romanize_text(korean_item, lang_name)
        
        print(f"Filipino: {filipino_item} | Korean: {korean_item} ({romanized_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
