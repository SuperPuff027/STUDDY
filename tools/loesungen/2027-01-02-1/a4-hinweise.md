Hinweise zu den Programmieraufgaben 04.06 m–w (Skript S. 98–105). Das Muster ist immer

`%[Flags][Breite][.Genauigkeit][Längenangabe]Umwandlungsspezifizierer`

Bei jeder Aufgabe zuerst überlegen, **welches Feld** gemeint ist, dann die Ausgabe im Skript Zeichen für Zeichen vergleichen.

## 04.06 m: `short` mit `h` und `hh`
Längenangaben aus der Tabelle S. 97. `h` steht für `short`, `hh` für `char`.

## 04.06 n und o: Breite
Die Breite ist eine Zahl direkt vor dem Spezifizierer. Ist sie kleiner als die Ausgabe, passiert nichts. Ist sie größer, wird links mit Leerzeichen aufgefüllt. In n bei `short` die passende Längenangabe nicht vergessen, sonst steht `ffffffff` da.

## 04.06 p: 2 Nachkommastellen
Genauigkeit mit Punkt davor.

## 04.06 q: Mindest-Stellenzahl 1, 3, 6
Bei Ganzzahlen heißt die Genauigkeit „Mindestanzahl Ziffern“, aufgefüllt wird mit Nullen.

## 04.06 r: höchstens 2 bzw. 9 Zeichen
Bei `%s` heißt die Genauigkeit „höchstens so viele Zeichen“. Die eckigen Klammern stehen im Formatstring.

## 04.06 s bis v: Flags
Die Flag-Tabelle steht auf S. 102 (`-`, `+`, Leerzeichen, `0`, `#`). Flags stehen direkt nach dem `%`.
- In t und v vergleichen: `0` mit Breite 8 gegenüber Genauigkeit 8. Zählt das Vorzeichen bzw. das `0x` zur Breite oder nicht?

## 04.06 w: `%n`
Nur nachvollziehen: Wie viele Zeichen stehen vor dem jeweiligen `%n`?
