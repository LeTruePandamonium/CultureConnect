import time
from korean_romanizer.romanizer import Romanizer  # For Korean Romanization

# Language and Category Data for Korean Alphabet
CATEGORIES_KOREAN = {
    "Alphabet": {
        "Korean": [
            "가", "나", "다", "라", "마",  # 5 basic vowels and consonants
            "바", "사", "아", "자", "차",  # 5 consonants: B, S, A, J, CH
            "카", "타", "파", "하",        # 4 consonants: K, T, P, H
            "거", "너", "더", "러", "머",  # 5 more vowels and consonants
            "버", "서", "어", "저", "처",  # 5 more consonants
            "커", "터", "퍼", "허"         # 4 more consonants
        ]
    }
}

# Romanization function for Korean
def romanize_text(text):
    return Romanizer(text).romanize()  # Convert Korean to Romanization

def main():
    print("Learning Korean Alphabet...")

    category = CATEGORIES_KOREAN["Alphabet"]
    korean_alphabets = category["Korean"]

    for lang_item in korean_alphabets:
        romanized_item = romanize_text(lang_item)
        print(f"Korean: {lang_item} | Romanized: {romanized_item}")
        time.sleep(2)  # 2-second delay before showing the next item

if __name__ == "__main__":
    main()
