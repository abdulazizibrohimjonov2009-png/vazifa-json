import json

with open("mahsulot.json", "r", encoding="utf-8") as f:
    mahsulotlar = json.load(f)

eng_qimmat = max(mahsulotlar, key=lambda x: x["narx"])
eng_arzon = min(mahsulotlar, key=lambda x: x["narx"])

print(f"Eng qimmat: {eng_qimmat['nomi']} — {eng_qimmat['narx']} so'm")
print(f"Eng arzon:  {eng_arzon['nomi']} — {eng_arzon['narx']} so'm")
