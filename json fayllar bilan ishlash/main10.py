import json
with open("a.json", "r", encoding="utf-8") as f:
    a_talabalar = json.load(f)
with open("b.json", "r", encoding="utf-8") as f:
    b_talabalar = json.load(f)
birlashtirilgan = a_talabalar + b_talabalar
natija = []
ism_set = set()
for t in birlashtirilgan:
    if t["ism"] not in ism_set:
        natija.append(t)
        ism_set.add(t["ism"])
for t in natija:
    print(f"{t['ism']} — {t['baho']}")
