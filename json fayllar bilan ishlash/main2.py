import json
talabalar = [
    {"ism": "Ali",   "baho": 90},
    {"ism": "Vali",  "baho": 78},
    {"ism": "Zara",  "baho": 95},
    {"ism": "Kamol", "baho": 82},
    {"ism": "Bek",   "baho": 91}
]
with open("talabalar.json", "w", encoding="utf-8") as f:
    json.dump(talabalar, f, ensure_ascii=False, indent=4)

print("'talabalar.json' fayliga ma'lumotlar saqlandi.")
