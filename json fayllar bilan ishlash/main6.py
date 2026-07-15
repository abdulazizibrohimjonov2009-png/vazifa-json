import json
with open("talabalar.json", "r", encoding="utf-8") as f:
    talabalar = json.load(f)
for talaba in talabalar:
    if talaba["baho"] > 85:
        print(talaba["ism"])
