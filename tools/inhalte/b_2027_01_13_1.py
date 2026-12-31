# Programmieren: Kontrollstrukturen, Kap. 8 (13.1., Block 1)
# Alle Zahlen mit gcc nachgerechnet. Keine Frage löst eine Skript-Aufgabe 08.xx.

FOLIEN = [
    {'titel': 'Verzweigen', 'teile': [
        {'text': '`if`/`else if`/`else` für Bereiche und Bedingungen, `switch` für feste ganzzahlige Werte.'},
        {'text': '`cond ? a : b` ist ein Ausdruck und liefert `a` oder `b`.'},
    ]},
    {'typ': 'falle', 'titel': '`switch` fällt durch', 'teile': [
        {'big': 'Ohne `break` läuft der Code in den nächsten `case` weiter.'},
        {'text': 'Und `if (a = 0)` ist eine Zuweisung, keine Abfrage: Die Bedingung ist immer falsch, und `a` ist danach 0.'},
    ]},
    {'titel': 'Drei Schleifen, eine Idee', 'teile': [
        {'liste': ['`while`: prüft vor jedem Durchlauf', '`do … while`: läuft mindestens einmal', '`for (Init; Bedingung; Schritt)`: Zähler an einer Stelle', '`break` verlässt die Schleife, `continue` springt zum nächsten Durchlauf']},
    ]},
]

THEMEN_EXTRA = {
    't1': {'zusammenfassung': '''- `if`/`else`: Alle Fälle abdecken, auch Grenzfälle wie Division durch 0
- `switch` nur für ganzzahlige Werte; ohne `break` fällt die Ausführung in den nächsten `case`
- `default` fängt alles andere ab'''},
    't2': {'zusammenfassung': '''- `while` kann 0-mal laufen, `do-while` läuft mindestens einmal
- `for`: Initialisierung einmal, dann Bedingung, Rumpf, Schritt, Bedingung, …
- `break` beendet die innerste Schleife, `continue` überspringt den Rest des Durchlaufs'''},
}

FRAGEN = [
    {'id': 'k1', 'thema': 't1', 'typ': 'zahl', 'frage': '`int a = 2, x = 0; switch (a) { case 1: x += 1; case 2: x += 2; case 3: x += 3; break; default: x += 10; }` Welchen Wert hat `x`?', 'richtig': 5, 'toleranz': 0,
     'erklaerung': 'Einstieg bei `case 2`: $x = 2$. Ohne `break` geht es in `case 3` weiter: $x = 5$. Erst dort steht `break`.'},
    {'id': 'k2', 'thema': 't1', 'typ': 'wahrfalsch', 'frage': '`int a = 5; if (a = 0) { … }` Der Block wird nie ausgeführt.', 'richtig': True,
     'erklaerung': '`a = 0` ist eine Zuweisung mit dem Wert 0, also immer falsch. Gemeint war meistens `a == 0`.'},
    {'id': 'k3', 'thema': 't2', 'typ': 'zahl', 'frage': 'Wie oft läuft `for (int i = 0; i < 10; i += 3)`?', 'richtig': 4, 'toleranz': 0,
     'erklaerung': '$i = 0, 3, 6, 9$. Bei $i = 12$ ist die Bedingung falsch.'},
    {'id': 'k4', 'thema': 't2', 'typ': 'zahl', 'frage': '`int n = 5; do { n++; } while (n < 0);` Welchen Wert hat `n` danach?', 'richtig': 6, 'toleranz': 0,
     'erklaerung': '`do-while` läuft mindestens einmal, erst danach wird geprüft.'},
    {'id': 'k5', 'thema': 't2', 'typ': 'zahl', 'frage': '`int s = 0; for (int i = 1; i <= 6; i++) { if (i % 2 == 0) continue; s += i; }` Welchen Wert hat `s`?', 'richtig': 9, 'toleranz': 0,
     'erklaerung': 'Gerade $i$ werden übersprungen: $1 + 3 + 5 = 9$.'},
    {'id': 'k6', 'thema': 't2', 'typ': 'reihenfolge', 'frage': 'Bring den Ablauf einer `for`-Schleife in die richtige Reihenfolge.',
     'schritte': ['Initialisierung, einmal', 'Bedingung prüfen', 'Rumpf ausführen', 'Schritt ausführen, etwa `i++`', 'Bedingung erneut prüfen'],
     'erklaerung': 'Die Initialisierung läuft nur einmal. Danach wiederholt sich Bedingung, Rumpf, Schritt, bis die Bedingung falsch ist.'},
    {'id': 'k7', 'thema': 't1', 'typ': 'zahl', 'frage': '`int n = 7, r; if (n > 10) r = 1; else if (n > 5) r = 2; else r = 3;` Welchen Wert hat `r`?', 'richtig': 2, 'toleranz': 0,
     'erklaerung': '$7 > 10$ ist falsch, $7 > 5$ ist wahr. Der erste zutreffende Zweig gewinnt, die übrigen werden nicht mehr geprüft.'},
    {'id': 'k8', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Welcher Ausdruck darf hinter `case` stehen?',
     'optionen': ['eine ganzzahlige Konstante wie `3` oder `\'+\'`', 'eine Variable wie `x`', 'eine Gleitkommazahl wie `2.5`', 'ein Vergleich wie `x > 3`'], 'richtig': 0,
     'erklaerung': '`switch` vergleicht auf Gleichheit mit ganzzahligen Konstanten. Zeichen wie `\'+\'` sind auch ganzzahlig. Für Bereiche und Vergleiche nimmt man `if`.'},
    {'id': 'k9', 'thema': 't1', 'typ': 'zahl', 'frage': '`char c = \'x\'; int r = 0; switch (c) { case \'a\': r = 1; break; default: r = 9; }` Welchen Wert hat `r`?', 'richtig': 9, 'toleranz': 0,
     'erklaerung': 'Kein `case` passt, also springt die Ausführung zu `default`.'},
    {'id': 'k10', 'thema': 't2', 'typ': 'zahl', 'frage': '`int i = 10; while (i < 5) { i++; }` Wie oft läuft der Rumpf?', 'richtig': 0, 'toleranz': 0,
     'erklaerung': '`while` prüft vor dem ersten Durchlauf. $10 < 5$ ist falsch, der Rumpf läuft nie.'},
    {'id': 'k11', 'thema': 't2', 'typ': 'zahl', 'frage': '`int i = 1; while (1) { if (i * i > 20) break; i++; }` Welchen Wert hat `i` danach?', 'richtig': 5, 'toleranz': 0,
     'erklaerung': '$4 \\cdot 4 = 16 \\le 20$, $5 \\cdot 5 = 25 > 20$: Bei $i = 5$ greift `break`, bevor erhöht wird.'},
    {'id': 'k12', 'thema': 't2', 'typ': 'zahl', 'frage': 'Wie oft wird `x` erhöht? `for (int i = 0; i < 3; i++) for (int j = 0; j < 4; j++) x++;`', 'richtig': 12, 'toleranz': 0,
     'erklaerung': 'Die innere Schleife läuft für jedes der 3 $i$ viermal: $3 \\cdot 4 = 12$.'},
]
