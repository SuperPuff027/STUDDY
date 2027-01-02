Hinweise zu den Programmieraufgaben 05.07 a–g (Skript „Programmieren in C“, Kapitel 5.7, S. 157–163).

## 05.07 a: `long` mal `float`
- `long l = 0x0123456789ABCDEF;` und `float f = 1.0;` in die leeren Zeilen.
- Beim Vergleich: Wie viele Stellen Genauigkeit hat ein `float` (Mantisse 23 Bit + 1)? In welchen Typ wird `l` bei `f * l` umgewandelt?

## 05.07 b und d: Umwandlungen zählen
Gehe jede Zeile durch und frage bei jedem Wert: Welcher Typ steht da, welcher Typ wird gebraucht?
- Literale wie `123` oder `1` haben den Typ `int`.
- Bei Rechnungen mit Typen kleiner als `int`: integer promotion.
- Bei der Zuweisung: Umwandlung in den Typ der linken Seite.
- Bei `printf`: default argument promotion (S. 94).

## 05.07 c: Wortbreite von `a + b`
`sizeof` liefert Bytes. Für Bit mit 8 multiplizieren. `sizeof` geht auch auf Ausdrücke.

## 05.07 e: Cast auf `short`
- Cast: Zieltyp in Klammern vor den Ausdruck.
- Warum abgeschnitten? Welche Bytes von `0x12345678` passen in einen `short`? Wann wird abgeschnitten, vor oder nach der Addition?

## 05.07 f: Nachkommastellen abschneiden
Umwandlung in einen Ganzzahltyp verwirft die Nachkommastellen. Das Ergebnis wieder `a` zuweisen.

## 05.07 g: `runden`
Trick: erst 0,5 addieren, dann die Nachkommastellen abschneiden. Rückgabetyp ist `double`.
