import time
from pypinyin import lazy_pinyin  # For Chinese Romanization

# Language and Category Data
CATEGORIES = {
    "5": {"name": "Animals", "data": {
        "Filipino": [
            "Aso", "Pusa", "Ibon", "Isda", "Kabayo", "Bibe", "Tigre", "Leopardo", "Elepante", "Giraffe",
            "Kangaroo", "Zebra", "Monkey", "Lions", "Pating"
        ],
        "Chinese": [
            "狗", "猫", "鸟", "鱼", "马", "鸭", "老虎", "豹子", "大象", "长颈鹿",
            "袋鼠", "斑马", "猴子", "狮子", "鲨鱼"
        ]
    }}
}

def romanize_text(text, lang):
    if lang == "Chinese":
        return " ".join(lazy_pinyin(text))  # Chinese Romanization
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Animals...")
    
    category = CATEGORIES["5"]  # Animals category
    lang_name_filipino = "Filipino"
    lang_name_chinese = "Chinese"
    
    print(f"Category: {category['name']}, Learning: {lang_name_filipino} and {lang_name_chinese}")
    
    filipino_animals = category['data']['Filipino']
    chinese_animals = category['data']['Chinese']
    
    min_length = min(len(filipino_animals), len(chinese_animals))
    
    for idx in range(min_length):
        filipino_animal = filipino_animals[idx]
        chinese_animal = chinese_animals[idx]
        pinyin = romanize_text(chinese_animal, lang_name_chinese)
        
        # Display Filipino, Chinese, and Pinyin
        print(f"Filipino: {filipino_animal} | Chinese: {chinese_animal} ({pinyin})")
        
        # Wait for 2 seconds before showing the next item
        time.sleep(2)

if __name__ == "__main__":
    main()
