import time
from pypinyin import lazy_pinyin  # For Chinese Romanization

# Language and Category Data
CATEGORIES = {
    "1": {"name": "Alphabet", "data": {
        "Chinese": list("阿八西的俄佛哥哈伊杰克勒马呢哦呸求日涩特乌维兹")[:26],  # First 26 Chinese characters (for the alphabet)
    }}
}

LANGUAGES = {"1": "Chinese"}

def romanize_text(text, lang):
    if lang == "Chinese":
        return " ".join(lazy_pinyin(text))  # Chinese Romanization
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Chinese Alphabets...")
    
    category = CATEGORIES["1"]  # Alphabet category
    lang_name = LANGUAGES["1"]
    
    print(f"Category: {category['name']}, Learning: {lang_name}")
    
    chinese_alphabets = category['data']['Chinese']
    
    for lang_item in chinese_alphabets:
        romanized_item = romanize_text(lang_item, lang_name)
        print(f"Chinese: {lang_item} ({romanized_item})")
        
        time.sleep(1)  # Delay of 1 second before showing the next item

if __name__ == "__main__":
    main()
