import json
kontaktlar = [
    {"ism": "Ali",   "telefon": "+998901234567", "shahar": "Toshkent"},
    {"ism": "Vali",  "telefon": "+998907654321", "shahar": "Samarqand"},
    {"ism": "Zara",  "telefon": "+998991112233", "shahar": "Toshkent"},
    {"ism": "Kamol", "telefon": "+998993334455", "shahar": "Buxoro"}
]
with open("kontaktlar.json", "w", encoding="utf-8") as f:
    json.dump(kontaktlar, f, ensure_ascii=False, indent=4)

print("'kontaktlar.json' fayliga ma'lumotlar saqlandi.")
