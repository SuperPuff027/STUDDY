# Computertechnik: Zahlendarstellung und arithmetische Schaltungen (27.12., Block 2)
# Abfragen verraten keine Lösung aus Probeklausur 1–3, Aufgaben 2 und 3 (18,625; die gegebenen Gleitkommazahlen;
# Multiplexer/Demultiplexer-Realisierung; generate/propagate; C2, CC2, GG0; Überlauf-Kriterium; Grund für +1).

FOLIEN = [
    {'titel': 'Alles ist ein Bitmuster', 'teile': [
        {'text': 'Mit $n$ Bits gibt es $2^n$ Muster. Was sie bedeuten, legt erst die Darstellung fest.'},
        {'formel': r'1111\,1010_2 = 250 \;\text{oder}\; -6'},
        {'big': 'Vorzeichenlos oder Zweierkomplement? Immer zuerst klären.'},
    ]},
    {'titel': 'Hex ist Binär in Viererpäckchen', 'teile': [
        {'formel': r'\texttt{0x3A} = 0011\;1010_2 = 58'},
        {'text': 'Je 4 Bit (ein Nibble) sind eine Hexziffer, je 3 Bit eine Oktalziffer.'},
        {'formel': r'v = \Big(\sum_{i=0}^{n-1} a_i\, b^i\Big)\, b^r'},
        {'text': 'Mit $r < 0$ bekommst du Nachkommastellen: $101101{,}01_2 = 45{,}25$.'},
    ]},
    {'titel': 'Zweierkomplement', 'teile': [
        {'text': 'Negieren: alle Bits invertieren, dann 1 addieren.'},
        {'formel': r'6 = 0000\,0110 \;\to\; 1111\,1001 \;\to\; 1111\,1010 = -6'},
        {'formel': r'-2^{n-1} \;\ldots\; 2^{n-1}-1'},
        {'text': 'Bei 8 Bit also $-128$ bis $127$. Subtraktion ist Addition mit dem Negierten.'},
    ]},
    {'titel': 'Gleitkomma nach IEEE 754', 'teile': [
        {'bild': 'schaltbilder/ct-ieee754.svg', 'alt': 'IEEE-754-Format'},
        {'formel': r'v = (-1)^s \cdot 1{,}f \cdot 2^{\,e-127}'},
        {'text': '32 Bit: 1 Vorzeichen, 8 Exponent, 23 Bruchteil. Exponent alle 0: denormalisiert. Alle 1: Unendlich oder NaN.'},
    ]},
    {'titel': 'Addieren in Hardware', 'teile': [
        {'bild': 'schaltbilder/ct-volladdierer.svg', 'alt': 'Volladdierer'},
        {'formel': r's_i = x_i \oplus y_i \oplus c_{i-1}'},
        {'text': 'Ripple-Carry: $n$ Volladdierer in Reihe. Der Übertrag läuft durch alle Stellen, deshalb ist das langsam.'},
        {'text': 'Carry-Look-Ahead berechnet die Überträge vorab mit Zusatzlogik und ist schneller.'},
    ]},
    {'titel': 'Multiplizieren und Speichern', 'teile': [
        {'text': 'Zwei $n$-Bit-Zahlen ergeben ein Produkt mit $2n$ Bit.'},
        {'liste': ['**kombinatorisch:** alle Teilprodukte $x_i \\wedge y_j$ auf einmal addieren, Aufwand etwa $n^2$',
                   '**sequentiell:** ein Addierer, $n$ Runden, wenig Hardware',
                   '**D-Flipflop:** übernimmt $D$ bei der steigenden Taktflanke; $n$ davon bilden ein Register']},
    ]},
    {'typ': 'falle', 'titel': 'Der Exponent ist verschoben', 'teile': [
        {'formel': r'e = E + 127'},
        {'big': 'Gespeichert wird nicht $E$, sondern $E + 127$.'},
        {'text': 'Und die führende 1 von $1{,}f$ steht nicht im Bitmuster, sie ist implizit.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {
        'zusammenfassung': '''Mit $n$ Ziffern zur Basis $b$ gibt es $b^n$ Werte. Die Stelle $i$ hat die Wertigkeit $b^i$:

$$v = \\Big(\\sum_{i=0}^{n-1} a_i\\, b^i\\Big)\\, b^r$$

- **Hex:** 4 Bit je Ziffer, Präfix `0x`. $\\texttt{0x2F} = 2 \\cdot 16 + 15 = 47$
- **Oktal:** 3 Bit je Ziffer, Präfix `0`
- **Nachkomma:** Stellen rechts vom Komma haben $2^{-1}, 2^{-2}, \\ldots$, etwa $0{,}01_2 = 0{,}25$
- **ASCII:** 7 Bit, 128 Zeichen, druckbar ab `0x20`. **UTF-8:** 1 bis 4 Byte, `0x00`–`0x7F` wie ASCII''',
        'karten': [('computertechnik', 'Hexadezimale Darstellung'), ('computertechnik', 'Basis eines Zahlensystems'), ('computertechnik', 'Wert einer vorzeichenlosen Festkommazahl'), ('computertechnik', 'UTF-8')],
    },
    't2': {
        'zusammenfassung': '''- **Vorzeichen und Betrag:** MSB ist das Vorzeichen. Es gibt $+0$ und $-0$.
- **Einerkomplement:** alle Bits invertieren. Doppelte Null bleibt.
- **Zweierkomplement:** invertieren und 1 addieren. Eine einzige Null, Bereich $-2^{n-1} \\ldots 2^{n-1}-1$.

Beispiel mit 8 Bit: $1001\\,0110_2$ hat das MSB 1, ist also negativ. Wert: $150 - 256 = -106$.

Subtraktion: $x - y = x + (-y)$. Ein Übertrag über das MSB hinaus wird verworfen.

Das Ergebnis muss in den Bereich passen. Bei 4 Bit ist $5 + 6 = 11$ zu groß: das Bitmuster $1011$ bedeutet $-5$.''',
        'bilder': ['schaltbilder/ct-zahlenring.svg'],
        'karten': [('computertechnik', 'Zweier-Komplement'), ('computertechnik', 'Einer-Komplement'), ('computertechnik', 'Vorzeichen und Betrag'), ('computertechnik', 'Subtraktion im Zweier-Komplement')],
    },
    't3': {
        'zusammenfassung': '''32 Bit: Vorzeichen $s$ (1 Bit), Exponent $e$ (8 Bit), Bruchteil $f$ (23 Bit), Bias $K = 127$. 64 Bit: 1 + 11 + 52, $K = 1023$.

$$v = (-1)^s \\cdot 1{,}f \\cdot 2^{\\,e-K}$$

**Kodieren** (Beispiel $5$): $5 = 101_2 = 1{,}01_2 \\cdot 2^2$, also $s = 0$, $e = 2 + 127 = 129 = 1000\\,0001_2$, $f = 0100\\ldots0$. Ergebnis `0x40A00000`.

**Sonderfälle:**
- $e = 0$, $f > 0$: denormalisiert, $0{,}f \\cdot 2^{1-K}$
- $e$ alle 1, $f = 0$: $\\pm\\infty$
- $e$ alle 1, $f > 0$: NaN

Der Abstand benachbarter Gleitkommazahlen wächst mit ihrem Betrag.''',
        'bilder': ['schaltbilder/ct-ieee754.svg'],
        'karten': [('computertechnik', 'IEEE 754 Format'), ('computertechnik', 'Normalisierte Gleitkommazahl'), ('computertechnik', 'Denormalisierte Gleitkommazahl'), ('computertechnik', 'NaN')],
    },
    't4': {
        'zusammenfassung': '''- **Halbaddierer:** $s_i = x_i \\oplus y_i$, $c_i = x_i \\wedge y_i$, ohne eingehenden Übertrag
- **Volladdierer:** $s_i = x_i \\oplus y_i \\oplus c_{i-1}$ und $c_i = (x_i \\wedge y_i) \\vee \\big(c_{i-1} \\wedge (x_i \\oplus y_i)\\big)$
- **Ripple-Carry:** $n$ Volladdierer in Reihe. Funktioniert vorzeichenlos und im Zweierkomplement. Langsam, weil der Übertrag durch alle Stellen läuft.
- **Carry-Look-Ahead:** Überträge per Zusatzlogik vorab berechnet. Große Addierer werden aus 4-Bit-Gruppen kaskadiert.
- **Laufzeit** zählst du in Gatterlaufzeiten $\\tau$ entlang des kritischen Pfads. Fan-In-Grenzen zwingen zu Gatterbäumen.''',
        'bilder': ['schaltbilder/ct-volladdierer.svg', 'schaltbilder/ct-ripple-carry.svg'],
        'karten': [('computertechnik', 'Halbaddierer'), ('computertechnik', 'Volladdierer'), ('computertechnik', 'Ripple-Carry-Addierer'), ('computertechnik', 'Kritischer Pfad'), ('computertechnik', 'Fan-In / Fan-Out')],
    },
    't5': {
        'zusammenfassung': '''- **Multiplexer:** wählt per Steuersignal einen Eingang aus. **Decoder:** genau ein Ausgang ist 1.
- **RS-Flipflop:** zwei rückgekoppelte NOR. $S = R = 1$ ist verboten.
- **D-Flipflop:** ein Dateneingang, keine verbotenen Zustände. Flankengesteuert: übernimmt $D$ bei steigender Flanke von $C$.
- **Register:** $n$ D-Flipflops mit gemeinsamem Takt.
- **Kombinatorischer Multiplizierer:** Teilprodukte $x_i \\wedge y_j$, Summe mit Halb- und Volladdierern, Ergebnis $2n$ Bit, Aufwand etwa $n^2$.
- **Sequentieller Multiplizierer:** ein Addierer, Multiplikand in MR, Produktregister PR, $n$ Runden.''',
        'bilder': ['schaltbilder/ct-d-flipflop.svg'],
        'karten': [('computertechnik', 'Asynchrones RS-Flipflop'), ('computertechnik', 'Taktflankengesteuertes D-Flipflop'), ('computertechnik', 'Register (Schaltung)'), ('computertechnik', 'Kombinatorischer Multiplizierer'), ('computertechnik', 'Sequentieller Multiplizierer')],
    },
}

FRAGEN = [
    {'id': 'f1', 'thema': 't1', 'typ': 'zahl', 'frage': 'Welchen Dezimalwert hat `0x2F`?', 'richtig': 47, 'toleranz': 0,
     'erklaerung': '$2 \\cdot 16 + 15 = 47$. F steht für 15.'},
    {'id': 'f2', 'thema': 't1', 'typ': 'zahl', 'frage': 'Welchen Dezimalwert hat $101101{,}01_2$?', 'richtig': 45.25, 'toleranz': 0,
     'erklaerung': '$32 + 8 + 4 + 1 = 45$ vor dem Komma, dahinter $0 \\cdot 2^{-1} + 1 \\cdot 2^{-2} = 0{,}25$.'},
    {'id': 'f3', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Wie lautet `0x3A` binär?',
     'optionen': ['$0011\\,1010$', '$0011\\,1100$', '$0101\\,1010$', '$0011\\,0110$'], 'richtig': 0,
     'erklaerung': 'Jede Hexziffer wird zu 4 Bit: $3 = 0011$, $A = 1010$.'},
    {'id': 'f4', 'thema': 't1', 'typ': 'zahl', 'frage': 'Wie viele verschiedene Werte lassen sich mit 10 Bit darstellen?', 'richtig': 1024, 'toleranz': 0,
     'erklaerung': '$2^{10} = 1024$.'},
    {'id': 'f5', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Wie lautet $-6$ als 8-Bit-Zahl im Zweierkomplement?',
     'optionen': ['$1111\\,1010$', '$1111\\,1001$', '$1000\\,0110$', '$0000\\,0110$'], 'richtig': 0,
     'erklaerung': '$6 = 0000\\,0110$, invertiert $1111\\,1001$, plus 1 ergibt $1111\\,1010$. $1111\\,1001$ wäre das Einerkomplement, $1000\\,0110$ Vorzeichen und Betrag.'},
    {'id': 'f6', 'thema': 't2', 'typ': 'zahl', 'frage': 'Welchen Wert hat die 8-Bit-Zweierkomplementzahl $1001\\,0110$?', 'richtig': -106, 'toleranz': 0,
     'erklaerung': 'MSB 1, also negativ. Vorzeichenlos gelesen ist es $150$, im Zweierkomplement $150 - 256 = -106$.'},
    {'id': 'f7', 'thema': 't2', 'typ': 'zahl', 'frage': 'Welche ist die kleinste Zahl im 8-Bit-Zweierkomplement?', 'richtig': -128, 'toleranz': 0,
     'erklaerung': 'Der Bereich ist $-2^{n-1} \\ldots 2^{n-1} - 1$, also $-128 \\ldots 127$. Er ist asymmetrisch, weil es nur eine Null gibt.'},
    {'id': 'f8', 'thema': 't2', 'typ': 'zahl', 'frage': '4-Bit-Zweierkomplement: $0101 + 0110$. Welchen Wert hat das Bitmuster des Ergebnisses?', 'richtig': -5, 'toleranz': 0,
     'erklaerung': 'Das Bitmuster ist $1011$, im Zweierkomplement $11 - 16 = -5$. Das richtige Ergebnis $11$ liegt außerhalb von $-8 \\ldots 7$.'},
    {'id': 'f9', 'thema': 't2', 'typ': 'reihenfolge', 'frage': 'Bring die Schritte in die richtige Reihenfolge: $x - y$ im Zweierkomplement mit $n$ Bit berechnen.',
     'schritte': ['$x$ und $y$ mit $n$ Bit binär hinschreiben', 'Alle Bits von $y$ invertieren', '1 addieren, das ergibt $-y$', '$x + (-y)$ addieren, Übertrag über das MSB verwerfen'],
     'erklaerung': 'Subtraktion ist Addition mit dem Zweierkomplement. Erst negieren (invertieren, +1), dann addieren.'},
    {'id': 'f10', 'thema': 't3', 'typ': 'zahl', 'frage': 'Welchen Wert hat das 32-Bit-Muster `0x40A00000` nach IEEE 754?', 'richtig': 5, 'toleranz': 0,
     'erklaerung': '$0\\;1000\\,0001\\;0100\\ldots$: $s = 0$, $e = 129$, also $E = 2$. $1{,}01_2 = 1{,}25$, und $1{,}25 \\cdot 4 = 5$.'},
    {'id': 'f11', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Welches 32-Bit-Muster stellt $-6{,}5$ nach IEEE 754 dar?',
     'optionen': ['`0xC0D00000`', '`0x40D00000`', '`0xC0500000`', '`0xC1D00000`'], 'richtig': 0,
     'erklaerung': '$6{,}5 = 110{,}1_2 = 1{,}101_2 \\cdot 2^2$. $s = 1$, $e = 129 = 1000\\,0001$, $f = 1010\\ldots$. Zusammen $1100\\,0000\\,1101\\,0000\\ldots$ = `0xC0D00000`.'},
    {'id': 'f12', 'thema': 't3', 'typ': 'zahl', 'frage': 'Wie groß ist die Konstante $K$ (Bias) bei 32-Bit-Gleitkommazahlen?', 'richtig': 127, 'toleranz': 0,
     'erklaerung': 'Einfache Genauigkeit: $K = 127$. Doppelte Genauigkeit: $K = 1023$.'},
    {'id': 'f13', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Der Exponent hat nur Einsen, der Bruchteil ist $f = 0$. Was ist das?',
     'optionen': ['$\\pm\\infty$', 'NaN', 'eine denormalisierte Zahl', 'die Null'], 'richtig': 0,
     'erklaerung': 'Exponent alle 1 und $f = 0$ ist Unendlich, das Vorzeichen entscheidet. Mit $f > 0$ wäre es NaN.'},
    {'id': 'f14', 'thema': 't3', 'typ': 'reihenfolge', 'frage': 'Bring die Schritte in die richtige Reihenfolge: eine Dezimalzahl nach IEEE 754 (32 Bit) kodieren.',
     'schritte': ['Vorzeichenbit $s$ festlegen', 'Betrag in eine Binärzahl umwandeln', 'Normalisieren auf $1{,}f \\cdot 2^E$', '$e = E + 127$ als 8 Bit schreiben', '$f$ auf 23 Bit auffüllen und alles eintragen'],
     'erklaerung': 'Erst Vorzeichen und Binärzahl, dann normalisieren. Erst danach kennst du $E$ und kannst den verschobenen Exponenten bilden.'},
    {'id': 'f15', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Wie berechnet der Volladdierer die Summe $s_i$?',
     'optionen': ['$x_i \\oplus y_i \\oplus c_{i-1}$', '$x_i \\wedge y_i \\wedge c_{i-1}$', '$x_i \\vee y_i \\vee c_{i-1}$', '$(x_i \\oplus y_i) \\wedge c_{i-1}$'], 'richtig': 0,
     'erklaerung': 'Die Summe ist 1, wenn eine ungerade Zahl der drei Eingänge 1 ist. Das ist die dreifache XOR-Verknüpfung.'},
    {'id': 'f16', 'thema': 't4', 'typ': 'wahrfalsch', 'frage': 'Ein Ripple-Carry-Addierer funktioniert für vorzeichenlose Zahlen und für Zahlen im Zweierkomplement.', 'richtig': True,
     'erklaerung': 'Genau dafür ist das Zweierkomplement gemacht: Die Addition ist bitweise dieselbe, nur die Deutung des Ergebnisses unterscheidet sich.'},
    {'id': 'f17', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Warum ist der Ripple-Carry-Addierer bei großer Wortbreite langsam?',
     'optionen': ['Der Übertrag muss nacheinander durch alle Stellen laufen', 'Er braucht für jede Stelle einen eigenen Takt', 'Er rechnet nur mit Halbaddierern', 'Er muss das Ergebnis renormalisieren'], 'richtig': 0,
     'erklaerung': 'Jede Stelle wartet auf den Übertrag der vorherigen. Der kritische Pfad wächst linear mit $n$.'},
    {'id': 'f18', 'thema': 't5', 'typ': 'zahl', 'frage': 'Wie viele Bit braucht das Produkt zweier vorzeichenloser 8-Bit-Zahlen höchstens?', 'richtig': 16, 'toleranz': 0,
     'erklaerung': 'Ein $n$-Bit mal $n$-Bit-Produkt hat $2n$ Bit: $255 \\cdot 255 = 65025 < 2^{16}$.'},
    {'id': 'f19', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Wann übernimmt ein taktflankengesteuertes D-Flipflop den Wert von $D$?',
     'optionen': ['Im Moment, in dem $C$ von 0 auf 1 wechselt', 'Solange $C = 1$ ist', 'Solange $C = 0$ ist', 'Sobald sich $D$ ändert'], 'richtig': 0,
     'erklaerung': 'Flankengesteuert heißt: nur bei der steigenden Flanke. „Solange $C = 1$“ beschreibt das taktzustandsgesteuerte D-Flipflop.'},
    {'id': 'f20', 'thema': 't5', 'typ': 'wahrfalsch', 'frage': 'Beim asynchronen RS-Flipflop ist $S = R = 1$ ein erlaubter Speicherzustand.', 'richtig': False,
     'erklaerung': '$S = R = 1$ ist verboten, der Zustand wäre ungültig. Das D-Flipflop vermeidet das, weil es nur einen Dateneingang hat.'},
]
