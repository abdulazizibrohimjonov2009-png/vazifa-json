import json
talaba = {
    "ism": "Ali",
    "yosh": 20,
    "baho": 88
}
with open("talaba.json", "w", encoding="utf-8") as f:
    json.dump(talaba, f, ensure_ascii=False)

print("Ma'lumotlar 'talaba.json' fayliga saqlandi.")
