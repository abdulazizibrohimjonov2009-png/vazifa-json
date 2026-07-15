import json
with open("kontakt.json", "r", encoding="utf-8") as f:
    kontaktlar = json.load(f)
shahar = input("Shahar nomini kiriting: ")
topildi = False
for k in kontaktlar:
    if k["shahar"].lower() == shahar.lower():  
        print(f"{k['ism']}     {k['telefon']}")
        topildi = True
if not topildi:
    print("Bu shaharda kontakt yo'q")
