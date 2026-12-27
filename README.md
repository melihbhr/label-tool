# Label Tool: weigh boxes, label pallets

A small Python program that simulates a simple warehouse process:

**Weigh a box → check the weight → add it to a pallet → create the pallet label**

The messages on the screen are in German, because the tool is meant for warehouse workers in Germany.

## What it does

- Calculates the net weight (gross weight minus tare weight)
- Accepts both `12,48` and `12.48`
- Asks again if the input is not a number, or if the weight is zero, negative or too high
- Saves every box to a CSV file right away, so no data is lost if the program stops
- Shows the product, number of boxes and total weight when a pallet is finished

## How to run it

You only need Python 3 (tested with Python 3.12).

```
python label.py
```

| Input | What happens |
|---|---|
| `12,48` | adds a box with this gross weight in kg |
| `fertig` | finishes the pallet and starts the next one |
| `ende` | closes the program |

## Example

Pallet label on the screen:

```
--- Palettenlabel: Palette 1 ---
Artikel: Rohr 20 mm
Anzahl Kartons: 2
Gesamtgewicht netto: 20.18 kg
```

Saved in `boxes.csv` (pallet; box number; product; net weight in kg):

```
palette_1;1;Rohr 20 mm;12,13
palette_1;2;Rohr 20 mm;8,05
```

## Limits

- There is no real scale or printer. The weight is typed in, and the label is shown on the screen.
- The product and the tare weight are fixed in the code.
- After a restart, the pallet number starts at 1 again.

## Background

I built this project to learn the basics of Python and Git. I wrote the code with step-by-step guidance from Claude (AI), then tested and corrected it myself.
