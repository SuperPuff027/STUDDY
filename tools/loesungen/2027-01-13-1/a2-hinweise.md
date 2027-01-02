Hinweise zu den Programmieraufgaben 08.02 a–c (Skript S. 242–245). Keine fertige Lösung, nur Denkanstöße.

## 08.02 a) `switch` beobachten

- Was passiert bei Eingabe 2, wo das `break` fehlt?
- Was bei Eingabe 5?

## 08.02 b) Taschenrechner

- Steuerausdruck ist das Zeichen `c`. Auswahlkonstanten sind Zeichenkonstanten wie `'+'` (einfache Anführungszeichen).
- Nach jeder Rechnung `break`.
- `default`: Text ausgeben und mit `return -1;` aus `main` aussteigen, sonst würde die letzte Zeile ein uninitialisiertes `z` ausgeben.
- Warum steht in `scanf(" %c", &c)` ein Leerzeichen vor `%c`?

## 08.02 c) Jahreszeiten

- Mehrere `case`-Marken dürfen direkt hintereinanderstehen und teilen sich dann den Code.
- Pro Jahreszeit nur **ein** `break`.
- Dezember gehört zum Winter, obwohl er nicht neben 1 und 2 liegt. Die Reihenfolge der `case`-Marken ist frei.
- Den Rahmen (Variable, Eingabe) musst du selbst schreiben.
