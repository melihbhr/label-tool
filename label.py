product = "Rohr 20 mm"
tare_weight = 0.35 
max_weight = 50.00
pallet = []
while True:
    weight_text = input("Bitte geben Sie das Bruttogewicht in kg ein: ")
    if weight_text.strip().lower() == "fertig":
        print("keine mehr Etiket gedruckt werden.")
        break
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
        print(f"Anzahl der Artikel: {len(pallet)}")
        print(f"Gesamtnetto: {sum(pallet):.2f} kg")
if len(pallet) == 0:
    print("pallet ist leer. Kein Palettenlabel gedruckt.")
else:
    print(f"Artikel: {product}")
    print(f"Anzahl der Artikel auf der Palette: {len(pallet)}")
    print(f"Gesamtnetto auf der Palette: {sum(pallet):.2f} kg")
    print("Palettenlabel gedruckt.")
