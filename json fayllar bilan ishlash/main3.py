import json

mahsulotlar = []

while True:
    nomi = input("Mahsulot nomini kiriting (bo'sh qoldirsangiz to'xtaydi): ")
    if nomi == "":
        break  
    narx = int(input("Mahsulot narxini kiriting: "))
    mahsulotlar.append({"nomi": nomi, "narx": narx})
with open("mahsulotlar.json", "w", encoding="utf-8") as f:
    json.dump(mahsulotlar, f, ensure_ascii=False, indent=4)

print("'mahsulotlar.json' fayliga ma'lumotlar saqlandi.")
