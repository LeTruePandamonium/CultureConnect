import time
from pypinyin import lazy_pinyin  # For Chinese Romanization

# Language and Category Data
CATEGORIES = {
    "4": {"name": "Colors", "data": {
        "Filipino": ["Pula", "Berde", "Asul", "Dilaw", "Itim", "Kahel", "Luntian", "Puti", "Rosado", "Violet"],
        "Chinese": ["红", "绿", "蓝", "黄", "黑", "橙", "青", "白", "粉红", "紫"]
    }}
}

def romanize_text(text, lang):
    if lang == "Chinese":
        return " ".join(lazy_pinyin(text))  # Chinese Romanization
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Colors...")
    
    category = CATEGORIES["4"]  # Colors category
    lang_name_filipino = "Filipino"
    lang_name_chinese = "Chinese"
    
    print(f"Category: {category['name']}, Learning: {lang_name_filipino} and {lang_name_chinese}")
    
    filipino_colors = category['data']['Filipino']
    chinese_colors = category['data']['Chinese']
    
    min_length = min(len(filipino_colors), len(chinese_colors))
    
    for idx in range(min_length):
        filipino_color = filipino_colors[idx]
        chinese_color = chinese_colors[idx]
        pinyin = romanize_text(chinese_color, lang_name_chinese)
        
        # Display Filipino, Chinese, and Pinyin
        print(f"Filipino: {filipino_color} | Chinese: {chinese_color} ({pinyin})")
        
        # Wait for 2 seconds before showing the next item
        time.sleep(2)

if __name__ == "__main__":
    main()
