# Programmieren: Datentypen und Variablen, Kap. 5.1–5.6 (5.1., Block 1)
# Größen für 64-Bit-Linux (Eikon) mit gcc geprüft. Andere Werte als in den Skript-Aufgaben 05.04–05.06.

FOLIEN = [
    {'titel': 'Deklaration, Definition, Initialisierung', 'teile': [
        {'liste': ['**Deklaration:** macht Name und Typ bekannt', '**Definition:** legt das Objekt im Speicher an', '**Initialisierung:** Wert schon beim Anlegen, `int a = 3;`']},
        {'text': 'Eine lokale Variable ohne Initialisierung hat einen unbestimmten Wert.'},
    ]},
    {'titel': 'Ganzzahltypen auf dem Eikon-Rechner', 'teile': [
        {'liste': ['`char` 1 Byte', '`short` 2 Byte', '`int` 4 Byte', '`long` 8 Byte']},
        {'formel': r'\text{signed: } -2^{n-1} \ldots 2^{n-1}-1 \qquad \text{unsigned: } 0 \ldots 2^n - 1'},
        {'text': 'Der Standard legt nur Mindestgrößen fest. Auf dem 8-Bit-Mikrocontroller ist `int` nur 2 Byte groß.'},
    ]},
    {'titel': 'Gleitkomma und `bool`', 'teile': [
        {'text': '`float` 4 Byte, `double` 8 Byte. `bool` kennt nur `true` (1) und `false` (0).'},
        {'text': '`_BitInt(N)` gibt eine Ganzzahl mit genau $N$ Bit.'},
    ]},
    {'titel': 'Literale', 'teile': [
        {'liste': ['`0x1F` hex = 31', '`017` oktal = 15', '`0b101` binär = 5', 'Suffix: `10u`, `10L`, `2.5f`', 'Zifferntrenner: `1\'000\'000`']},
    ]},
    {'typ': 'falle', 'titel': 'Die führende Null', 'teile': [
        {'big': '`017` ist nicht 17, sondern 15.'},
        {'text': 'Eine führende 0 macht das Literal oktal.'},
    ]},
    {'titel': 'Zeichen und Zeichenketten', 'teile': [
        {'text': '`\'A\'` ist ein Zeichen mit dem Wert 65. `"Hallo"` ist eine Zeichenkette: 5 Zeichen plus die Endmarke `\'\\0\'`, also 6 Byte.'},
        {'text': 'UTF-8 kodiert ASCII-Zeichen mit 1 Byte, andere mit 2 bis 4 Byte. Ein Umlaut braucht 2 Byte.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {'zusammenfassung': '''- Deklaration: Name und Typ bekannt machen; Definition: Speicher anlegen
- Initialisierung beim Anlegen; ohne sie ist eine lokale Variable unbestimmt
- Eine Variable ist ein Objekt mit Namen, Typ, Adresse und Wert'''},
    't2': {'zusammenfassung': '''- Eikon (64-Bit-Linux): `char` 1, `short` 2, `int` 4, `long` 8, `float` 4, `double` 8 Byte
- `signed char`: $-128 \\ldots 127$, `unsigned char`: $0 \\ldots 255$
- `unsigned` rechnet modulo $2^n$: Überlauf fängt wieder bei 0 an
- `bool`, `_BitInt(N)`, `_Complex`, Dezimaltypen kennen'''},
    't3': {'zusammenfassung': '''- Präfixe: `0x` hex, `0` oktal, `0b` binär
- Suffixe: `u`, `l`, `ll` bei Ganzzahlen; `f` macht `float`, ohne Suffix ist `2.5` ein `double`
- Zifferntrenner `'` nur zur Lesbarkeit'''},
    't4': {'zusammenfassung': '''- Zeichenkette = `char`-Array mit `'\\0'` am Ende
- `sizeof("Hallo")` ist 6
- Zeichenliteral `'A'` hat den Wert 65'''},
    't5': {'zusammenfassung': '''- Unicode ordnet jedem Zeichen einen Codepoint zu
- UTF-8: 1 bis 4 Codeunits zu je 8 Bit, ASCII bleibt 1 Byte
- UTF-16: Codeunits zu je 16 Bit'''},
}

FRAGEN = [
    {'id': 'd1', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Was macht `int a;` innerhalb einer Funktion?',
     'optionen': ['Es definiert `a`, der Wert ist unbestimmt', 'Es definiert `a` mit dem Wert 0', 'Es deklariert `a` nur, ohne Speicher', 'Es ist ein Fehler'], 'richtig': 0,
     'erklaerung': 'Die Variable wird angelegt, aber nicht initialisiert. Ihr Wert ist zufällig, bis du einen zuweist.'},
    {'id': 'd2', 'thema': 't1', 'typ': 'wahrfalsch', 'frage': 'Bei `int a = 3;` ist `= 3` eine Initialisierung und keine Zuweisung.', 'richtig': True,
     'erklaerung': 'Der Wert wird beim Anlegen gesetzt. Eine Zuweisung wäre `a = 3;` in einer späteren Anweisung.'},
    {'id': 'd3', 'thema': 't2', 'typ': 'zahl', 'frage': 'Wie viele Byte hat ein `int` auf dem Eikon-Rechner (64-Bit-Linux)?', 'richtig': 4, 'toleranz': 0,
     'erklaerung': '`short` 2, `int` 4, `long` 8 Byte.'},
    {'id': 'd4', 'thema': 't2', 'typ': 'zahl', 'frage': 'Welchen größten Wert kann ein `unsigned char` speichern?', 'richtig': 255, 'toleranz': 0,
     'erklaerung': '8 Bit ohne Vorzeichen: $2^8 - 1 = 255$.'},
    {'id': 'd5', 'thema': 't2', 'typ': 'zahl', 'frage': '`unsigned char u = 200; u = u + 100;` Welchen Wert hat `u`?', 'richtig': 44, 'toleranz': 0,
     'erklaerung': '$300$ passt nicht in 8 Bit. Gespeichert wird $300 \\bmod 256 = 44$.'},
    {'id': 'd6', 'thema': 't2', 'typ': 'zahl', 'frage': 'Welcher ist der kleinste Wert eines `signed char`?', 'richtig': -128, 'toleranz': 0,
     'erklaerung': 'Zweierkomplement mit 8 Bit: $-2^7 = -128$ bis $2^7 - 1 = 127$.'},
    {'id': 'd7', 'thema': 't2', 'typ': 'zahl', 'frage': 'Wie viele Byte hat ein `double`?', 'richtig': 8, 'toleranz': 0,
     'erklaerung': '`float` hat 4, `double` 8 Byte.'},
    {'id': 'd8', 'thema': 't3', 'typ': 'zahl', 'frage': 'Welchen Dezimalwert hat das Literal `017`?', 'richtig': 15, 'toleranz': 0,
     'erklaerung': 'Die führende 0 macht es oktal: $1 \\cdot 8 + 7 = 15$.'},
    {'id': 'd9', 'thema': 't3', 'typ': 'zahl', 'frage': 'Welchen Dezimalwert hat das Literal `0x1F`?', 'richtig': 31, 'toleranz': 0,
     'erklaerung': '$1 \\cdot 16 + 15 = 31$.'},
    {'id': 'd10', 'thema': 't3', 'typ': 'zahl', 'frage': 'Welchen Dezimalwert hat das Literal `0b101`?', 'richtig': 5, 'toleranz': 0,
     'erklaerung': '$4 + 0 + 1 = 5$.'},
    {'id': 'd11', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Welchen Typ hat das Literal `2.5` ohne Suffix?',
     'optionen': ['`double`', '`float`', '`long double`', '`int`'], 'richtig': 0,
     'erklaerung': 'Gleitkomma-Literale ohne Suffix sind `double`. `2.5f` wäre `float`, `2.5L` wäre `long double`.'},
    {'id': 'd12', 'thema': 't4', 'typ': 'zahl', 'frage': 'Wie viele Byte belegt `"Hallo"` im Speicher?', 'richtig': 6, 'toleranz': 0,
     'erklaerung': '5 Zeichen plus die Endmarke `\'\\0\'`.'},
    {'id': 'd13', 'thema': 't4', 'typ': 'zahl', 'frage': 'Welchen Wert hat `\'A\' + 1`?', 'richtig': 66, 'toleranz': 0,
     'erklaerung': '`\'A\'` hat den ASCII-Wert 65. Zeichen sind in C ganze Zahlen.'},
    {'id': 'd14', 'thema': 't5', 'typ': 'zahl', 'frage': 'Wie viele Byte braucht das Zeichen „ä“ in UTF-8?', 'richtig': 2, 'toleranz': 0,
     'erklaerung': 'ASCII-Zeichen brauchen 1 Byte, „ä“ (U+00E4) liegt außerhalb und braucht 2 Byte.'},
    {'id': 'd15', 'thema': 't5', 'typ': 'wahrfalsch', 'frage': 'In UTF-8 werden die ASCII-Zeichen genauso kodiert wie in ASCII.', 'richtig': True,
     'erklaerung': 'Die Codepoints 0 bis 127 sind in UTF-8 je ein Byte mit demselben Wert.'},
]
