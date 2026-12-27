product = "Rohr 20 mm"
tare_weight = 0.35 
max_weight = 50.00
pallet_number = 1
pallet = []
while True:
    weight_text = input(f"Palette {pallet_number} - Bruttogewicht in kg ('fertig' oder 'ende'): ")
    command = weight_text.strip().lower()
    if command == "ende":
        break
    if command == "fertig":
        if len(pallet) == 0:
            print("Palette ist leer. Kein Palettenlabel gedruckt.")
        else:
            print(f"--- Palettenlabel: Palette {pallet_number} ---")
            print(f"Artikel: {product}")
            print(f"Anzahl Kartons: {len(pallet)}")
            print(f"Gesamtgewicht netto: {sum(pallet):.2f} kg")
            pallet_number += 1
            pallet = []
        continue
    try:
        gross_weight = float(weight_text.replace(",", "."))
    except ValueError:
        print("Ungültige Eingabe. Bitte geben Sie eine Zahl ein. Z. B. 12,48 oder 12.48.")
        continue
    net_weight = gross_weight - tare_weight
    if net_weight < 0:
        print("Netto-Gewicht ist negativ.")
        print("Kein Etikett gedruckt.")
    elif net_weight == 0:
        print("Netto-Gewicht ist null.")
        print("Kein Etikett gedruckt.")  
    elif net_weight > max_weight:
        print("Netto-Gewicht überschreitet das maximale Gewicht.")
        print("Kein Etikett gedruckt.")  
    else:
        print(f"Artikel: {product}")
        print(f"Netto: {net_weight:.2f} kg")
        pallet.append(net_weight)
        net_text = f"{net_weight:.2f}".replace(".", ",")
        with open("boxes.csv", "a", encoding="utf-8") as file:
            file.write(f"palette_{pallet_number};{len(pallet)};{product};{net_text}\n")
        print(f"Anzahl Kartons: {len(pallet)}")
        print(f"Gesamtnetto: {sum(pallet):.2f} kg")