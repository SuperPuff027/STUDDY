Hinweise zu den Programmieraufgaben 09.05 a–e (Skript S. 274–281). Keine fertige Lösung, nur Denkanstöße.

## 09.05 a) Vektor skalieren

- `read_vector`: Schleife bis höchstens 100. Erst in eine Hilfsvariable einlesen, bei 0 abbrechen (`break`), sonst speichern.
- Rückgabewert ist der Schleifenindex beim Abbruch: Das ist genau die Anzahl.
- `scale_vector`: jedes Element mal `s`. Das Array wird im Original geändert (call by reference).
- `print_vector`: Leerzeichen nur **zwischen** den Elementen, nicht nach dem letzten.

## 09.05 b) Skalarprodukt

- `read_vector(v, n)` hat jetzt zwei Betriebsarten: $n = 0$ (bis zur Eingabe 0) und $n > 0$ (genau $n$ Elemente, auch eine 0 wird dann gespeichert).
- `dot_product`: Summe über $v_1[i]\cdot v_2[i]$. Summenvariable mit 0 starten.
- Test aus dem Skript: Ergebnis −10.00.

## 09.05 c)–e) Arrays elementweise ändern

- Ein Zähler für die geänderten Elemente, eine Schleife über alle `l` Elemente.
- Gerade: `a[i] % 2 == 0`.
- Ungerade: Vorsicht, `-3 % 2` ist in C **−1**, nicht 1. Welche Bedingung ist also sicher?
- Negativ: `a[i] < 0`.
