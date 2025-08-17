import time
from pypinyin import lazy_pinyin  # For Chinese Romanization

# Language and Category Data
CATEGORIES = {
    "3": {"name": "Shapes", "data": {
        "Filipino": ["Bilog", "Parihaba", "Tatsulok", "Obalo", "Puso", "Kwadrado", "Paralelogramo", "Trapezoid", "Rombo"],
        "Chinese": ["圆", "矩形", "三角形", "椭圆", "心形", "正方形", "平行四边形", "梯形", "菱形"]
    }}
}

def romanize_text(text, lang):
    if lang == "Chinese":
        return " ".join(lazy_pinyin(text))  # Chinese Romanization
    return text  # Default case

def main():
    print("Welcome to the Tutoring System!")
    print("Learning Shapes in Filipino and Chinese...")
    
    category = CATEGORIES["3"]  # Shapes category
    print(f"Category: {category['name']}, Learning shapes in Filipino and Chinese...")
    
    filipino_shapes = category['data']['Filipino']
    chinese_shapes = category['data']['Chinese']
    
    for filipino_item, chinese_item in zip(filipino_shapes, chinese_shapes):
        romanized_chinese_item = romanize_text(chinese_item, "Chinese")
        
        # Display Filipino and Chinese
        print(f"Filipino: {filipino_item} | Chinese: {chinese_item} ({romanized_chinese_item})")
        
        time.sleep(2)  # Delay of 2 seconds before showing the next item

if __name__ == "__main__":
    main()
