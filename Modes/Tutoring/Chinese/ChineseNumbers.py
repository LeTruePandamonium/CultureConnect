import time
from pypinyin import lazy_pinyin  # For Chinese Romanization

# Language and Category Data
CATEGORIES = {
    "2": {"name": "Numbers", "data": {
        "Filipino": ["Isa", "Dalawa", "Tatlo", "Apat", "Lima", "Anim", "Pito", "Walo", "Siyam", "Sampu"],
        "Chinese": ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十"]
    }}
}

def romanize_text(text, lang):
    if lang == "Chinese":
        return " ".join(lazy_pinyin(text))  # Chinese Romanization
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Numbers in Filipino and Chinese...")
    
    category = CATEGORIES["2"]  # Numbers category
    print(f"Category: {category['name']}, Learning numbers in Filipino and Chinese...")
    
    filipino_numbers = category['data']['Filipino']
    chinese_numbers = category['data']['Chinese']
    
    for filipino_item, chinese_item in zip(filipino_numbers, chinese_numbers):
        romanized_chinese_item = romanize_text(chinese_item, "Chinese")
        
        # Display Filipino and Chinese
        print(f"Filipino: {filipino_item} | Chinese: {chinese_item} ({romanized_chinese_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
