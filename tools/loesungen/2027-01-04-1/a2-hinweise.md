Hinweise zu den Programmieraufgaben 06.03 a und 06.04 a–d (Skript Kapitel 6.3 und 6.4).

## 06.03 a: Reihenfolge der Parameter
Argumente werden nach der **Position** zugeordnet, nicht nach dem Namen. Schreib auf, was beim Aufruf `f(a, b)` in den ersten und was in den zweiten Parameter von `f(int b, int a)` kopiert wird.

## 06.04 a: Maschinencode
Suche die zwei `str`-Befehle, die einen Wert auf den Stack schreiben: einer in `_f`, einer in `_main`. Über welches Register wird der Wert übergeben?

## 06.04 b: Adressen ausgeben
- Adresse einer Variablen: `&a`.
- Spezifizierer für Adressen: `%p` (Tabelle S. 91). Sauber ist ein Cast nach `(void *)`.
- Eine Ausgabe in `main` vor dem Aufruf, eine in `f`.

## 06.04 c: call by value
Vermutung aufschreiben, dann ausführen. Welche Variable ändert `a = 2;` in `f`?

## 06.04 d: call by reference
- Aufruf: `f(&a)`.
- Parameter wird ein Zeiger: `int *a`.
- In `f` über den Zeiger schreiben: `*a = 2;`.

## 06.04 d (Auswahlfrage)
Die Funktion kommt nur dann an die Original-Daten, wenn eine **Adresse** übergeben wird. Arrays und Zeichenketten werden als Zeiger auf das erste Element übergeben. Prüfe jede Zeile: Wird ein Wert kopiert oder eine Adresse?
