import json
with open("talabalar.json", "r", encoding="utf-8") as f:
    talabalar = json.load(f)
for talaba in talabalar:
    print(f"Ism: {talaba['ism']}, Baho: {talaba['baho']}")
