product = "Rohr 20 mm"
gross_weight = 12.48
tare_weight = 0.35 
max_weight = 50.00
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
    print(f"netto: {net_weight:.2f} kg")