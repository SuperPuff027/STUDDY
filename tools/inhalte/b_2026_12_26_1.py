# Programmieren: Operatoren und Kontrollstrukturen (26.12., Block 1)
# Alle Zahlen mit gcc nachgerechnet. Keine Frage löst eine Skript-Aufgabe 07.04 oder 08.xx (andere Werte und Beispiele).

FOLIEN = [
    {'titel': 'Ganzzahlig bleibt ganzzahlig', 'teile': [
        {'text': 'Sind beide Operanden ganzzahlig, schneidet `/` die Nachkommastellen ab, in Richtung 0.'},
        {'formel': r'17 / 5 = 3, \qquad 17 \,\%\, 5 = 2, \qquad -17 \,\%\, 5 = -2'},
        {'text': 'Der Rest hat in C das Vorzeichen des linken Operanden. Ist ein Operand `double`, rechnet C in Gleitkomma: `17 / 5.0` ergibt `3.4`.'},
    ]},
    {'titel': 'Vorher oder nachher erhöhen', 'teile': [
        {'liste': ['`++a`: erst erhöhen, dann den neuen Wert verwenden', '`a++`: erst den alten Wert verwenden, dann erhöhen']},
        {'text': 'Mit `a = 5` ergibt `a++ + 2` den Wert 7, danach ist `a = 6`.'},
    ]},
    {'titel': 'Wahr ist 1, falsch ist 0', 'teile': [
        {'text': 'Vergleiche und logische Operatoren liefern `int`: 1 oder 0. Jeder Wert ungleich 0 gilt als wahr.'},
        {'big': '`&&` und `||` werten nur so weit aus, wie nötig.'},
        {'text': 'Bei `0 && …` wird der rechte Teil nie ausgeführt, bei `1 || …` auch nicht.'},
    ]},
    {'titel': 'Bits mit Masken', 'teile': [
        {'liste': ['**setzen:** `x |= (1 << i)`', '**löschen:** `x &= ~(1 << i)`', '**umschalten:** `x ^= (1 << i)`', '**prüfen:** `if (x & (1 << i))`']},
        {'text': '`1 << i` ist eine Maske mit genau einer 1 an Stelle $i$. Die übrigen Bits bleiben unverändert.'},
    ]},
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
    't1': {'zusammenfassung': '''- Ganzzahldivision schneidet in Richtung 0 ab: $17/5 = 3$, $-17/5 = -3$
- `%` ist der Rest, mit dem Vorzeichen des linken Operanden: $-17 \\,\\%\\, 5 = -2$
- Ein `double`-Operand macht den ganzen Ausdruck zu Gleitkomma
- Punkt vor Strich, Klammern im Zweifel immer'''},
    't2': {'zusammenfassung': '''- `++a` erhöht zuerst, `a++` liefert zuerst den alten Wert
- Vergleiche liefern 1 oder 0
- Gleitkommazahlen nicht mit `==` vergleichen, sondern den Betrag der Differenz mit einer kleinen Schranke
- `&&` und `||` brechen ab, sobald das Ergebnis feststeht (Kurzschlussauswertung)'''},
    't3': {'zusammenfassung': '''- `&` UND, `|` ODER, `^` XOR, `~` Komplement, `<<` und `>>` schieben
- Bit $i$ setzen: `x |= (1 << i)`, löschen: `x &= ~(1 << i)`, umschalten: `x ^= (1 << i)`
- Ein Halbbyte ausmaskieren: `x & 0x0F` (untere 4 Bit)'''},
    't4': {'zusammenfassung': '''- `Bedingung ? A : B` wertet nur einen der beiden Ausdrücke aus
- `sizeof` liefert die Größe in Byte als `size_t`, Ausgabe mit `%zu`; `sizeof(char)` ist immer 1'''},
    't5': {'zusammenfassung': '''- `if`/`else`: Alle Fälle abdecken, auch Grenzfälle wie Division durch 0
- `switch` nur für ganzzahlige Werte; ohne `break` fällt die Ausführung in den nächsten `case`
- `default` fängt alles andere ab'''},
    't6': {'zusammenfassung': '''- `while` kann 0-mal laufen, `do-while` läuft mindestens einmal
- `for`: Initialisierung einmal, dann Bedingung, Rumpf, Schritt, Bedingung, …
- `break` beendet die innerste Schleife, `continue` überspringt den Rest des Durchlaufs'''},
}

FRAGEN = [
    {'id': 'f1', 'thema': 't1', 'typ': 'zahl', 'frage': 'Welchen Wert hat `17 / 5` in C?', 'richtig': 3, 'toleranz': 0,
     'erklaerung': 'Beide Operanden sind `int`, also Ganzzahldivision: Die Nachkommastellen von $3{,}4$ fallen weg.'},
    {'id': 'f2', 'thema': 't1', 'typ': 'zahl', 'frage': 'Welchen Wert hat `-17 % 5` in C?', 'richtig': -2, 'toleranz': 0,
     'erklaerung': '$-17 / 5 = -3$ (Richtung 0), und $-17 - (-3 \\cdot 5) = -2$. Der Rest hat das Vorzeichen des linken Operanden.'},
    {'id': 'f3', 'thema': 't1', 'typ': 'zahl', 'frage': 'Welchen Wert hat `17 / 5.0`?', 'richtig': 3.4, 'toleranz': 0,
     'erklaerung': '`5.0` ist `double`, also wird `17` umgewandelt und in Gleitkomma geteilt.'},
    {'id': 'f4', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Was ergibt `(double)(7 / 2)`?',
     'optionen': ['`3.0`', '`3.5`', '`4.0`', 'einen Compilerfehler'], 'richtig': 0,
     'erklaerung': 'Die Klammer wird zuerst ausgewertet: `7 / 2` ist ganzzahlig `3`. Erst danach wird umgewandelt. Für `3.5` müsste man vorher umwandeln: `(double)7 / 2`.'},
    {'id': 'f5', 'thema': 't2', 'typ': 'zahl', 'frage': '`int a = 5; int b = a++ + 2;` Welchen Wert hat `b`?', 'richtig': 7, 'toleranz': 0,
     'erklaerung': '`a++` liefert den alten Wert 5, also $b = 5 + 2 = 7$. Danach ist `a = 6`.'},
    {'id': 'f6', 'thema': 't2', 'typ': 'zahl', 'frage': '`int a = 3; int b = ++a * 2;` Welchen Wert hat `b`?', 'richtig': 8, 'toleranz': 0,
     'erklaerung': '`++a` erhöht zuerst auf 4, dann $4 \\cdot 2 = 8$.'},
    {'id': 'f7', 'thema': 't2', 'typ': 'wahrfalsch', 'frage': '`0.1 + 0.2 == 0.3` ergibt in C den Wert 1.', 'richtig': False,
     'erklaerung': 'Es ergibt 0. $0{,}1$, $0{,}2$ und $0{,}3$ sind binär nicht exakt darstellbar, die Summe weicht im letzten Bit ab. Gleitkommazahlen vergleicht man über den Betrag der Differenz.'},
    {'id': 'f8', 'thema': 't2', 'typ': 'zahl', 'frage': '`int x = 0, y = 5; int r = (x != 0) && (y / x > 1);` Welchen Wert hat `r`?', 'richtig': 0, 'toleranz': 0,
     'erklaerung': '`x != 0` ist 0, also steht das Ergebnis von `&&` schon fest. `y / x` wird nie ausgewertet, es gibt keine Division durch 0.'},
    {'id': 'f9', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Wie setzt du Bit 4 von `x` auf 1, ohne die anderen Bits zu ändern?',
     'optionen': ['`x |= (1 << 4);`', '`x &= (1 << 4);`', '`x = (1 << 4);`', '`x ^= ~(1 << 4);`'], 'richtig': 0,
     'erklaerung': 'ODER mit einer Maske, die nur an Stelle 4 eine 1 hat. `&=` würde alle anderen Bits löschen, `=` überschreibt alles.'},
    {'id': 'f10', 'thema': 't3', 'typ': 'zahl', 'frage': '`unsigned char a = 0xB6;` Welchen Dezimalwert hat `a & 0x0F`?', 'richtig': 6, 'toleranz': 0,
     'erklaerung': '`0x0F` lässt nur das untere Halbbyte stehen: `0xB6` → `0x06` = 6.'},
    {'id': 'f11', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Was ergibt `0x5A ^ 0xFF`?',
     'optionen': ['`0xA5`', '`0x5A`', '`0xFF`', '`0x00`'], 'richtig': 0,
     'erklaerung': 'XOR mit lauter Einsen kippt jedes Bit: $0101\\,1010 \\to 1010\\,0101$ = `0xA5`.'},
    {'id': 'f12', 'thema': 't3', 'typ': 'zahl', 'frage': 'Welchen Wert hat `1 << 5`?', 'richtig': 32, 'toleranz': 0,
     'erklaerung': 'Um 5 Stellen nach links schieben heißt mit $2^5 = 32$ multiplizieren.'},
    {'id': 'f13', 'thema': 't4', 'typ': 'zahl', 'frage': '`int x = 3;` Welchen Wert hat `x > 3 ? 10 : 20`?', 'richtig': 20, 'toleranz': 0,
     'erklaerung': '`3 > 3` ist falsch, also wird der Ausdruck hinter dem Doppelpunkt genommen.'},
    {'id': 'f14', 'thema': 't4', 'typ': 'zahl', 'frage': 'Welchen Wert hat `sizeof(char)`?', 'richtig': 1, 'toleranz': 0,
     'erklaerung': '`sizeof` zählt in Einheiten von `char`. `sizeof(char)` ist deshalb immer 1.'},
    {'id': 'f15', 'thema': 't5', 'typ': 'zahl', 'frage': '`int a = 2, x = 0; switch (a) { case 1: x += 1; case 2: x += 2; case 3: x += 3; break; default: x += 10; }` Welchen Wert hat `x`?', 'richtig': 5, 'toleranz': 0,
     'erklaerung': 'Einstieg bei `case 2`: $x = 2$. Ohne `break` geht es in `case 3` weiter: $x = 5$. Erst dort steht `break`.'},
    {'id': 'f16', 'thema': 't5', 'typ': 'wahrfalsch', 'frage': '`int a = 5; if (a = 0) { … }` Der Block wird nie ausgeführt.', 'richtig': True,
     'erklaerung': '`a = 0` ist eine Zuweisung mit dem Wert 0, also immer falsch. Gemeint war meistens `a == 0`.'},
    {'id': 'f17', 'thema': 't6', 'typ': 'zahl', 'frage': 'Wie oft läuft `for (int i = 0; i < 10; i += 3)`?', 'richtig': 4, 'toleranz': 0,
     'erklaerung': '$i = 0, 3, 6, 9$. Bei $i = 12$ ist die Bedingung falsch.'},
    {'id': 'f18', 'thema': 't6', 'typ': 'zahl', 'frage': '`int n = 5; do { n++; } while (n < 0);` Welchen Wert hat `n` danach?', 'richtig': 6, 'toleranz': 0,
     'erklaerung': '`do-while` läuft mindestens einmal, erst danach wird geprüft.'},
    {'id': 'f19', 'thema': 't6', 'typ': 'zahl', 'frage': '`int s = 0; for (int i = 1; i <= 6; i++) { if (i % 2 == 0) continue; s += i; }` Welchen Wert hat `s`?', 'richtig': 9, 'toleranz': 0,
     'erklaerung': 'Gerade $i$ werden übersprungen: $1 + 3 + 5 = 9$.'},
    {'id': 'f20', 'thema': 't6', 'typ': 'reihenfolge', 'frage': 'Bring den Ablauf einer `for`-Schleife in die richtige Reihenfolge.',
     'schritte': ['Initialisierung, einmal', 'Bedingung prüfen', 'Rumpf ausführen', 'Schritt ausführen, etwa `i++`', 'Bedingung erneut prüfen'],
     'erklaerung': 'Die Initialisierung läuft nur einmal. Danach wiederholt sich Bedingung, Rumpf, Schritt, bis die Bedingung falsch ist.'},
]
