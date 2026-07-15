import json
with open("talabalara.json", "r", encoding="utf-8") as f:
    talabalar = json.load(f)
baholar = [t["baho"] for t in talabalar]
ortacha = sum(baholar) / len(baholar)
eng_yuqori = max(talabalar, key=lambda x: x["baho"])
eng_past = min(talabalar, key=lambda x: x["baho"])
print(f"O'rtacha baho: {ortacha}")
print(f"Eng yuqori:    {eng_yuqori['baho']} — {eng_yuqori['ism']}")
print(f"Eng past:      {eng_past['baho']} — {eng_past['ism']}")
