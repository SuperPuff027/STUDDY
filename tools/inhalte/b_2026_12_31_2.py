# Programmieren: Typumwandlung, Zeiger, const, Kap. 5.7–5.9 (31.12., Block 2)
# Zahlen mit gcc auf 64-Bit-Linux nachgerechnet. Andere Werte als in den Skript-Aufgaben 05.07–05.09.

FOLIEN = [
    {'titel': 'C wandelt still um', 'teile': [
        {'liste': ['**Integer Promotion:** `char` und `short` werden vor dem Rechnen zu `int`', '**übliche arithmetische Umwandlung:** der „kleinere“ Typ wird an den „größeren“ angepasst, etwa `int` → `double`', '**Zuweisung:** der Wert wird in den Zieltyp umgewandelt, notfalls abgeschnitten']},
    ]},
    {'titel': 'Der Cast', 'teile': [
        {'formel': r'\texttt{(double) a / b}'},
        {'text': 'Erst `a` umwandeln, dann teilen: echte Division. `(int)3.99` ist 3, `(int)-3.99` ist −3: abgeschnitten, nicht gerundet.'},
    ]},
    {'titel': 'Adresse und Inhalt', 'teile': [
        {'liste': ['`&x`: Adresse von `x`', '`int *p = &x;`: Zeiger auf `int`', '`*p`: der Wert an der Adresse, also `x`']},
        {'text': 'Auf 64-Bit-Systemen ist jeder Zeiger 8 Byte groß, egal worauf er zeigt.'},
    ]},
    {'titel': 'Rechnen mit Zeigern', 'teile': [
        {'text': '`p + 1` zeigt auf das nächste Objekt, nicht auf das nächste Byte.'},
        {'formel': r'\text{Adresse}(p + k) = \text{Adresse}(p) + k \cdot \texttt{sizeof(*p)}'},
        {'text': 'Die Differenz zweier Zeiger zählt Objekte. `nullptr` (früher `NULL`) zeigt auf nichts.'},
    ]},
    {'titel': 'Byte-Reihenfolge', 'teile': [
        {'text': 'Little Endian: Das niederwertigste Byte liegt an der kleinsten Adresse. `0x11223344` liegt als `44 33 22 11` im Speicher.'},
    ]},
    {'typ': 'falle', 'titel': 'Wo steht `const`?', 'teile': [
        {'liste': ['`const int *p`: Wert über `p` nicht änderbar, `p` selbst schon', '`int *const p`: `p` fest, Wert änderbar']},
        {'text': '`volatile` zwingt den Compiler, jeden Zugriff wirklich auszuführen.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {'zusammenfassung': '''- `char`, `short` → `int` vor jeder Rechnung (Integer Promotion)
- gemischte Typen: Anpassung an den größeren Typ, `int` mit `double` → `double`
- Vorsicht `signed` mit `unsigned`: `-1 < 1u` ist falsch, weil `-1` zu einem großen `unsigned` wird'''},
    't2': {'zusammenfassung': '''- `(Typ) Ausdruck` wandelt explizit um
- Gleitkomma → Ganzzahl schneidet in Richtung 0 ab
- Ganzzahl in kleineren Typ: Es bleiben die unteren Bits'''},
    't3': {'zusammenfassung': '''- `&x` Adresse, `*p` Inhalt, `*&x == x`
- `void *` kann man nicht dereferenzieren, erst in einen Zeigertyp umwandeln
- `sizeof` eines Zeigers: 8 Byte auf 64-Bit-Systemen'''},
    't4': {'zusammenfassung': '''- `p + k` zeigt `k` Objekte weiter
- `p2 - p1` zählt Objekte, nicht Bytes
- Little Endian: niederwertigstes Byte an der kleinsten Adresse
- `nullptr` (C23) bzw. `NULL` zeigt auf nichts'''},
    't5': {'zusammenfassung': '''- `const int a`: nicht zuweisbar, nur initialisierbar
- `const int *p` schützt den Wert, `int *const p` den Zeiger
- `volatile`: Zugriffe nicht wegoptimieren'''},
}

FRAGEN = [
    {'id': 'z1', 'thema': 't1', 'typ': 'zahl', 'frage': 'Welchen Wert hat `5 / 2 * 2`?', 'richtig': 4, 'toleranz': 0,
     'erklaerung': 'Von links: `5 / 2` ist ganzzahlig 2, dann $2 \\cdot 2 = 4$.'},
    {'id': 'z2', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Welchen Typ hat `1 + 2.0`?',
     'optionen': ['`double`', '`int`', '`float`', '`long`'], 'richtig': 0,
     'erklaerung': 'Die `1` wird an den größeren Typ angepasst. `2.0` ist ein `double`-Literal.'},
    {'id': 'z3', 'thema': 't1', 'typ': 'wahrfalsch', 'frage': '`int i = -1; unsigned int u = 1;` Der Ausdruck `i < u` ist wahr.', 'richtig': False,
     'erklaerung': '`i` wird zu `unsigned` umgewandelt und wird zu $2^{32} - 1$, also größer als 1. Gemischte Vergleiche von `signed` und `unsigned` sind eine typische Falle.'},
    {'id': 'z4', 'thema': 't1', 'typ': 'wahrfalsch', 'frage': 'Bei `short s, t;` wird `s * t` als `int` berechnet.', 'richtig': True,
     'erklaerung': 'Integer Promotion: `char` und `short` werden vor dem Rechnen zu `int`.'},
    {'id': 'z5', 'thema': 't2', 'typ': 'zahl', 'frage': 'Welchen Wert hat `(int)-3.99`?', 'richtig': -3, 'toleranz': 0,
     'erklaerung': 'Die Umwandlung schneidet in Richtung 0 ab, sie rundet nicht.'},
    {'id': 'z6', 'thema': 't2', 'typ': 'auswahl', 'frage': '`int a = 7, b = 2;` Welcher Ausdruck ergibt `3.5`?',
     'optionen': ['`(double) a / b`', '`(double)(a / b)`', '`a / b`', '`(int)(a / (double) b)`'], 'richtig': 0,
     'erklaerung': 'Der Cast muss vor der Division wirken. `(double)(a / b)` teilt erst ganzzahlig und ergibt `3.0`.'},
    {'id': 'z7', 'thema': 't2', 'typ': 'zahl', 'frage': 'Welchen Wert hat `(char) 300` (8-Bit-`char` mit Vorzeichen)?', 'richtig': 44, 'toleranz': 0,
     'erklaerung': 'Es bleiben die unteren 8 Bit: $300 - 256 = 44$.'},
    {'id': 'z8', 'thema': 't3', 'typ': 'zahl', 'frage': '`int x = 5; int *p = &x; *p = *p + 1;` Welchen Wert hat `x`?', 'richtig': 6, 'toleranz': 0,
     'erklaerung': '`*p` ist `x` selbst. Die Zuweisung über den Zeiger ändert `x`.'},
    {'id': 'z9', 'thema': 't3', 'typ': 'zahl', 'frage': 'Wie viele Byte hat ein `int *` auf einem 64-Bit-System?', 'richtig': 8, 'toleranz': 0,
     'erklaerung': 'Ein Zeiger speichert eine Adresse, und Adressen haben dort 64 Bit, egal auf welchen Typ er zeigt.'},
    {'id': 'z10', 'thema': 't4', 'typ': 'zahl', 'frage': '`int a[4]; int *p = &a[0];` Um wie viele Byte liegt `p + 3` hinter `p`?', 'richtig': 12, 'toleranz': 0,
     'erklaerung': '$3 \\cdot \\texttt{sizeof(int)} = 3 \\cdot 4 = 12$ Byte.'},
    {'id': 'z11', 'thema': 't4', 'typ': 'zahl', 'frage': '`double d[5];` Welchen Wert hat `&d[4] - &d[1]`?', 'richtig': 3, 'toleranz': 0,
     'erklaerung': 'Die Zeigerdifferenz zählt Objekte, nicht Bytes: $4 - 1 = 3$.'},
    {'id': 'z12', 'thema': 't4', 'typ': 'auswahl', 'frage': '`unsigned int w = 0x11223344;` Welches Byte liegt auf einem Little-Endian-Rechner an der Adresse `&w`?',
     'optionen': ['`0x44`', '`0x11`', '`0x22`', '`0x33`'], 'richtig': 0,
     'erklaerung': 'Little Endian legt das niederwertigste Byte an die kleinste Adresse.'},
    {'id': 'z13', 'thema': 't5', 'typ': 'auswahl', 'frage': '`const int *p = &x;` Was ist verboten?',
     'optionen': ['`*p = 5;`', '`p = &y;`', '`int z = *p;`', '`p++;`'], 'richtig': 0,
     'erklaerung': '`p` zeigt auf `const int`: Lesen geht, Schreiben über `p` nicht. Der Zeiger selbst darf woanders hinzeigen.'},
    {'id': 'z14', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Wozu dient `volatile`?',
     'optionen': ['Der Compiler darf Zugriffe auf die Variable nicht wegoptimieren', 'Die Variable kann nicht geändert werden', 'Die Variable liegt in einem Register', 'Die Variable wird mit 0 initialisiert'], 'richtig': 0,
     'erklaerung': 'Mit `volatile` liest und schreibt der Compiler die Variable bei jedem Zugriff wirklich, etwa bei Hardware-Registern oder Warteschleifen.'},
]
