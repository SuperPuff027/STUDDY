# Schaltungstheorie: Zweitore und Mehrtore (27.12., Block 1)
# Schreibweise wie im Skriptum: Kettenmatrix mit -i2, ü als Übersetzungsverhältnis, R_d Gyrationswiderstand.

FOLIEN = [
    {'titel': 'Ein Zweitor, vier Größen', 'teile': [
        {'bild': 'schaltbilder/zweitor.svg', 'alt': 'Zweitor mit Tor 1 und Tor 2'},
        {'text': 'An jedem Tor eine Spannung und ein Strom: $u_1, i_1, u_2, i_2$.'},
        {'big': 'Zwei davon gibst du vor, die anderen zwei folgen daraus.'},
    ]},
    {'titel': 'Welche Matrix wofür', 'teile': [
        {'formel': r'\boldsymbol u = R\,\boldsymbol i \qquad \boldsymbol i = G\,\boldsymbol u'},
        {'text': '$R$ gibt Spannungen aus Strömen, $G$ Ströme aus Spannungen. Existieren beide, ist $R = G^{-1}$.'},
        {'formel': r'\begin{bmatrix}u_1\\ i_1\end{bmatrix} = A\begin{bmatrix}u_2\\ -i_2\end{bmatrix}'},
        {'text': '$A$ verbindet Tor 1 mit Tor 2. Dazu die Hybridformen $H$ und $H\'$.'},
    ]},
    {'titel': 'So misst du ein Element', 'teile': [
        {'formel': r'g_{21} = \left.\frac{i_2}{u_1}\right|_{u_2 = 0}'},
        {'text': 'Eine Größe anlegen, die andere steuernde Größe auf null setzen. Bei $G$ heißt null: Kurzschluss. Bei $R$ heißt null: Leerlauf.'},
        {'formel': r'r_{12} = \left.\frac{u_1}{i_2}\right|_{i_1 = 0}'},
    ]},
    {'titel': 'Eigenschaften ablesen', 'teile': [
        {'liste': ['**reziprok:** $R = R^{\\mathrm T}$, $G = G^{\\mathrm T}$ oder $\\det A = 1$',
                   '**antireziprok:** $\\det A = -1$',
                   '**verlustlos:** $R = -R^{\\mathrm T}$, also $\\boldsymbol u^{\\mathrm T}\\boldsymbol i = 0$',
                   '**umkehrbar:** zusätzlich $r_{11} = r_{22}$']},
    ]},
    {'titel': 'Die Spezialisten', 'teile': [
        {'bild': 'schaltbilder/uebertrager.svg', 'alt': 'Idealer Übertrager'},
        {'text': '**Übertrager:** $u_1 = ü\\,u_2$, $i_2 = -ü\\,i_1$. Macht aus $R$ am Ausgang $ü^2 R$ am Eingang.'},
        {'text': '**Gyrator:** macht aus $R$ den dualen Widerstand $R_d^2 / R$.'},
        {'text': '**Nullor:** $A = \\boldsymbol 0$. **NIK:** macht aus $R$ einen negativen Widerstand $-k^2 R$.'},
    ]},
    {'titel': 'Zusammenschalten', 'teile': [
        {'formel': r'\text{parallel: } G = G_1 + G_2'},
        {'formel': r'\text{in Serie: } R = R_1 + R_2'},
        {'formel': r'\text{in Kette: } A = A_1\,A_2'},
        {'text': 'Addieren gilt nur, wenn an allen Teilzweitoren die Torbedingung erfüllt ist.'},
    ]},
    {'titel': 'Mehrtore: dieselben Ideen, größere Matrizen', 'teile': [
        {'text': 'Ein $p$-Tor hat $2p$ Größen und einen Betriebsraum der Dimension $p$.'},
        {'formel': r'\text{höchstens } \binom{2p}{p} \text{ explizite Formen}'},
        {'text': 'Reziprok heißt weiter $R = R^{\\mathrm T}$, verlustlos $R = -R^{\\mathrm T}$.'},
    ]},
    {'typ': 'falle', 'titel': 'In der Kettenbeschreibung steht −i₂', 'teile': [
        {'formel': r'\begin{bmatrix}u_1\\ i_1\end{bmatrix} = A\begin{bmatrix}u_2\\ \boldsymbol{-}\,i_2\end{bmatrix}'},
        {'big': 'Wer das Minus vergisst, verliert die Aufgabe.'},
        {'text': 'Es sorgt dafür, dass bei der Kettenschaltung einfach $A_1 A_2$ herauskommt.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {
        'zusammenfassung': '''Ein Zweitor hat vier Größen $u_1, i_1, u_2, i_2$. Ein streng lineares Zweitor legt zwei davon durch die anderen zwei fest. Es gibt sechs explizite Formen:

- $\\boldsymbol u = R\\,\\boldsymbol i$ (stromgesteuert), $\\boldsymbol i = G\\,\\boldsymbol u$ (spannungsgesteuert)
- Hybrid: $[u_1, i_2]^{\\mathrm T} = H\\,[i_1, u_2]^{\\mathrm T}$, invers hybrid mit $H'$
- Kette: $[u_1, i_1]^{\\mathrm T} = A\\,[u_2, -i_2]^{\\mathrm T}$, invers mit $A'$

**Messvorschrift:** Ein Element ist ein Quotient zweier Größen, während die andere unabhängige Größe null ist.

$$g_{21} = \\left.\\frac{i_2}{u_1}\\right|_{u_2=0} \\qquad r_{11} = \\left.\\frac{u_1}{i_1}\\right|_{i_2=0}$$

Spannung null heißt Kurzschluss, Strom null heißt Leerlauf. Existieren $R$ und $G$, gilt $R = G^{-1}$.''',
        'bilder': ['schaltbilder/zweitor.svg'],
        'karten': [('schaltungstheorie', 'Leitwertsmatrix $G$'), ('schaltungstheorie', 'Widerstandsmatrix $R$'), ('schaltungstheorie', 'Kettenmatrix $A$'), ('schaltungstheorie', 'Hybridmatrix $H$'), ('schaltungstheorie', 'Bedeutung von $r_{11}$, $r_{22}$')],
    },
    't2': {
        'zusammenfassung': '''- **Reziprok** (Übertragungssymmetrie): $R = R^{\\mathrm T}$, $G = G^{\\mathrm T}$, bei $H$: $h_{12} = -h_{21}$, bei $A$: $\\det A = 1$
- **Antireziprok:** $R = -R^{\\mathrm T}$ bis auf die Diagonale, $\\det A = -1$ (Gyrator, NIK)
- **Verlustlos:** $p_1 + p_2 = \\boldsymbol u^{\\mathrm T}\\boldsymbol i = 0$ in jedem Betriebspunkt, streng linear $R = -R^{\\mathrm T}$
- **Passiv:** $\\boldsymbol u^{\\mathrm T}\\boldsymbol i \\ge 0$. Nur die Summe zählt, ein einzelnes Tor darf Leistung abgeben.
- **Umkehrbar (symmetrisch):** Tortausch ändert nichts, also $g_{11} = g_{22}$ und $g_{12} = g_{21}$

Beispiel: $A = \\begin{bmatrix}2 & 3\\,\\Omega\\\\ 1\\,\\text{S} & 2\\end{bmatrix}$ hat $\\det A = 4 - 3 = 1$, ist also reziprok.''',
        'karten': [('schaltungstheorie', 'Reziprozität (Übertragungssymmetrie)'), ('schaltungstheorie', 'Antireziprok'), ('schaltungstheorie', 'Verlustloses Zweitor'), ('schaltungstheorie', 'Passives Zweitor'), ('schaltungstheorie', 'Umkehrbares (symmetrisches) Zweitor')],
    },
    't3': {
        'zusammenfassung': '''Einordnung über die Kettenmatrix $A$: alle vier Elemente null → Nullor, drei null → gesteuerte Quelle, Hauptdiagonale null → Inverter (Gyrator), Nebendiagonale null → Konverter (Übertrager, NIK).

- **Gesteuerte Quellen:** VCVS $u_2 = \\mu u_1$, VCCS $i_2 = g u_1$ (Eingang Leerlauf), CCVS $u_2 = r i_1$, CCCS $i_2 = \\beta i_1$ (Eingang Kurzschluss)
- **Nullor:** Nullator am Eingang ($u_1 = i_1 = 0$), Norator am Ausgang
- **Idealer Übertrager:** $u_1 = ü\\,u_2$, $i_2 = -ü\\,i_1$. Abschluss $R$ wirkt am Eingang als $ü^2 R$.
- **Gyrator:** $R = \\begin{bmatrix}0 & -R_d\\\\ R_d & 0\\end{bmatrix}$. Abschluss $R$ wirkt als $R_d^2 / R$.
- **NIK:** Abschluss $R$ wirkt als $-k^2 R$''',
        'bilder': ['schaltbilder/gesteuerte-quellen.svg', 'schaltbilder/gyrator.svg'],
        'karten': [('schaltungstheorie', 'Klassifikation spezieller Zweitore'), ('schaltungstheorie', 'Idealer Übertrager'), ('schaltungstheorie', 'Gyrator'), ('schaltungstheorie', 'Negativ-Immittanz-Konverter (NIK)'), ('schaltungstheorie', 'CCVS')],
    },
    't4': {
        'zusammenfassung': '''- **Parallel–parallel:** Spannungen gleich, Ströme addieren sich → $G = G_1 + G_2$
- **Serie–Serie:** Ströme gleich, Spannungen addieren sich → $R = R_1 + R_2$
- **Serie–parallel** (Eingänge Serie, Ausgänge parallel) → $H = H_1 + H_2$
- **Parallel–Serie** → $H' = H'_1 + H'_2$
- **Kette:** Ausgang von 1 an Eingang von 2 → $A = A_1 A_2$, Reihenfolge zählt

Die Additionsregeln gelten nur, wenn die Torbedingungen an allen Teilzweitoren erfüllt sind. Ein idealer 1:1-Übertrager erzwingt sie. In der Kette sind sie automatisch erfüllt.''',
        'bilder': ['schaltbilder/kettenschaltung.svg'],
        'karten': [('schaltungstheorie', 'Parallelschaltung von Zweitoren'), ('schaltungstheorie', 'Serienschaltung von Zweitoren'), ('schaltungstheorie', 'Hybride Zweitorschaltungen'), ('schaltungstheorie', 'Kettenschaltung'), ('schaltungstheorie', 'Torbedingung bei Zweitorschaltungen')],
    },
    't5': {
        'zusammenfassung': '''Ein $p$-Tor hat den Torspannungsvektor $\\boldsymbol u$ und den Torstromvektor $\\boldsymbol i$, beide in $\\mathbb R^p$. Der Betriebsraum hat die Dimension $p$.

- höchstens $\\binom{2p}{p}$ explizite Formen, beim Dreitor also 20
- $\\boldsymbol i = G\\boldsymbol u$, $\\boldsymbol u = R\\boldsymbol i$, Hybridform mit Torgruppen $a$ und $b$
- Kettenform nur bei gerader Torzahl $2m$, Kette wieder $A = A_1 A_2$
- reziprok: $R = R^{\\mathrm T}$; verlustlos: $R = -R^{\\mathrm T}$; passiv: $R + R^{\\mathrm T}$ positiv semidefinit
- Beispiele: Mehrwicklungsübertrager, Zirkulator (verlustlos, nicht reziprok), Multiplizierer und Dividierer (nichtlinear)''',
        'bilder': ['schaltbilder/zirkulator.svg'],
        'karten': [('schaltungstheorie', 'Anzahl expliziter Beschreibungsformen eines p-Tors'), ('schaltungstheorie', 'Reziprokes p-Tor'), ('schaltungstheorie', 'Verlustloses p-Tor'), ('schaltungstheorie', 'Zirkulator')],
    },
}

FRAGEN = [
    {'id': 'f1', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Ein Zweitor hat $A = \\begin{bmatrix}2 & 3\\,\\Omega\\\\ 1\\,\\text{S} & 2\\end{bmatrix}$. Ist es reziprok?',
     'optionen': ['Ja, denn $\\det A = 1$', 'Nein, denn $a_{12} \\ne a_{21}$', 'Nein, denn $\\det A = 4$', 'Ja, denn $A$ ist symmetrisch'], 'richtig': 0,
     'erklaerung': '$\\det A = 2 \\cdot 2 - 3\\,\\Omega \\cdot 1\\,\\text{S} = 1$. Bei der Kettenmatrix heißt reziprok $\\det A = 1$, nicht $A = A^{\\mathrm T}$.'},
    {'id': 'f2', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Zwei Zweitore in Kette, erst $A_1$, dann $A_2$. Wie lautet die Gesamt-Kettenmatrix?',
     'optionen': ['$A_1 A_2$', '$A_2 A_1$', '$A_1 + A_2$', '$(A_1^{-1} + A_2^{-1})^{-1}$'], 'richtig': 0,
     'erklaerung': 'Die Reihenfolge zählt: Matrizen vertauschen im Allgemeinen nicht. Das erste Zweitor steht links.'},
    {'id': 'f3', 'thema': 't1', 'typ': 'zahl', 'frage': '$G = \\begin{bmatrix}2 & 1\\\\ 1 & 1\\end{bmatrix}\\text{S}$. Wie groß ist $r_{22}$?', 'richtig': 2, 'toleranz': 0.01, 'einheit': '$\\Omega$',
     'erklaerung': '$R = G^{-1}$. Mit $\\det G = 2 - 1 = 1\\,\\text{S}^2$ ist $R = \\begin{bmatrix}1 & -1\\\\ -1 & 2\\end{bmatrix}\\Omega$, also $r_{22} = 2\\,\\Omega$.'},
    {'id': 'f4', 'thema': 't3', 'typ': 'zahl', 'frage': 'Idealer Übertrager mit $ü = 2$, am Ausgang $3\\,\\Omega$. Wie groß ist der Eingangswiderstand?', 'richtig': 12, 'toleranz': 0.01, 'einheit': '$\\Omega$',
     'erklaerung': '$R_{\\text{ein}} = ü^2 R = 4 \\cdot 3\\,\\Omega = 12\\,\\Omega$.'},
    {'id': 'f5', 'thema': 't3', 'typ': 'zahl', 'frage': 'Gyrator mit $R_d = 2\\,\\Omega$, am Ausgang $4\\,\\Omega$. Wie groß ist der Eingangswiderstand?', 'richtig': 1, 'toleranz': 0.01, 'einheit': '$\\Omega$',
     'erklaerung': '$R_{\\text{ein}} = R_d^2 / R = 4\\,\\Omega^2 / 4\\,\\Omega = 1\\,\\Omega$. Der Gyrator wandelt in den dualen Widerstand.'},
    {'id': 'f6', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Unter welcher Bedingung misst man $g_{21}$?',
     'optionen': ['$u_2 = 0$, Tor 2 kurzgeschlossen', '$i_2 = 0$, Tor 2 im Leerlauf', '$u_1 = 0$, Tor 1 kurzgeschlossen', '$i_1 = 0$, Tor 1 im Leerlauf'], 'richtig': 0,
     'erklaerung': '$G$ ist spannungsgesteuert: $g_{21} = i_2 / u_1$, und die zweite steuernde Größe $u_2$ muss null sein.'},
    {'id': 'f7', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Welche Beschreibung hat $i_1$ und $u_2$ als unabhängige Größen?',
     'optionen': ['Hybridmatrix $H$', 'Inverse Hybridmatrix $H\'$', 'Kettenmatrix $A$', 'Widerstandsmatrix $R$'], 'richtig': 0,
     'erklaerung': '$[u_1, i_2]^{\\mathrm T} = H\\,[i_1, u_2]^{\\mathrm T}$: Strom an Tor 1 und Spannung an Tor 2 steuern. $H\'$ ist genau umgekehrt.'},
    {'id': 'f8', 'thema': 't2', 'typ': 'wahrfalsch', 'frage': 'Ein Zweitor mit $R = \\begin{bmatrix}0 & -5\\\\ 5 & 0\\end{bmatrix}\\Omega$ ist verlustlos.', 'richtig': True,
     'erklaerung': 'Es gilt $R = -R^{\\mathrm T}$, also $\\boldsymbol u^{\\mathrm T}\\boldsymbol i = \\boldsymbol i^{\\mathrm T} R\\,\\boldsymbol i = 0$. Das ist ein Gyrator mit $R_d = 5\\,\\Omega$.'},
    {'id': 'f9', 'thema': 't2', 'typ': 'wahrfalsch', 'frage': 'Ein passives Zweitor nimmt an jedem Tor einzeln Leistung auf.', 'richtig': False,
     'erklaerung': 'Passiv heißt nur $u_1 i_1 + u_2 i_2 \\ge 0$. Ein Tor darf Leistung abgeben, etwa beim Spannungsteiler, solange die Summe nicht negativ wird.'},
    {'id': 'f10', 'thema': 't2', 'typ': 'auswahl', 'frage': '$R = \\begin{bmatrix}4 & 1\\\\ 1 & 4\\end{bmatrix}\\Omega$. Welche Eigenschaften hat das Zweitor?',
     'optionen': ['reziprok und umkehrbar', 'reziprok, aber nicht umkehrbar', 'verlustlos', 'antireziprok'], 'richtig': 0,
     'erklaerung': '$R = R^{\\mathrm T}$ heißt reziprok. Mit $r_{11} = r_{22}$ ändert auch ein Tortausch nichts, also umkehrbar. Verlustlos wäre $R = -R^{\\mathrm T}$.'},
    {'id': 'f11', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Welche Kettenmatrix hat der Nullor?',
     'optionen': ['$A = \\boldsymbol 0$', 'Hauptdiagonale null', 'Nebendiagonale null', 'genau drei Elemente null'], 'richtig': 0,
     'erklaerung': 'Alle vier Elemente null ergibt den Nullor. Drei Nullen: gesteuerte Quelle. Hauptdiagonale null: Gyrator. Nebendiagonale null: Übertrager oder NIK.'},
    {'id': 'f12', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Eingang kurzgeschlossen, Ausgangsspannung proportional zum Eingangsstrom. Welche Quelle ist das?',
     'optionen': ['CCVS', 'VCVS', 'CCCS', 'VCCS'], 'richtig': 0,
     'erklaerung': 'Stromgesteuert (Eingang Kurzschluss, $u_1 = 0$) und Spannung am Ausgang: $u_2 = r\\,i_1$, die Current Controlled Voltage Source.'},
    {'id': 'f13', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Eingänge in Serie, Ausgänge parallel. Welche Matrizen addierst du?',
     'optionen': ['$H$', '$H\'$', '$R$', '$G$'], 'richtig': 0,
     'erklaerung': 'In Serie addieren sich die Spannungen bei gleichem Strom ($u_1$ aus $i_1$), parallel die Ströme bei gleicher Spannung ($i_2$ aus $u_2$). Das ist genau die Hybridform $H$.'},
    {'id': 'f14', 'thema': 't4', 'typ': 'zahl', 'frage': 'Parallelschaltung von $G_1 = \\begin{bmatrix}1 & -1\\\\ -1 & 2\\end{bmatrix}\\text{S}$ und $G_2 = \\begin{bmatrix}2 & 1\\\\ 1 & 1\\end{bmatrix}\\text{S}$, Torbedingungen erfüllt. Wie groß ist $r_{11}$ der Gesamtschaltung?', 'richtig': 1 / 3, 'toleranz': 0.005, 'einheit': '$\\Omega$',
     'erklaerung': '$G = G_1 + G_2 = \\begin{bmatrix}3 & 0\\\\ 0 & 3\\end{bmatrix}\\text{S}$, also $R = G^{-1} = \\begin{bmatrix}1/3 & 0\\\\ 0 & 1/3\\end{bmatrix}\\Omega$ und $r_{11} = 1/3\\,\\Omega \\approx 0{,}333\\,\\Omega$.'},
    {'id': 'f15', 'thema': 't5', 'typ': 'zahl', 'frage': 'Wie viele explizite Beschreibungsformen hat ein Dreitor höchstens?', 'richtig': 20, 'toleranz': 0,
     'erklaerung': 'Man wählt $p = 3$ der $2p = 6$ Torgrößen als unabhängige: $\\binom{6}{3} = 20$. Nicht jede davon muss existieren.'},
    {'id': 'f16', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Ein streng lineares Dreitor hat eine Widerstandsmatrix mit $R = R^{\\mathrm T}$. Was folgt daraus?',
     'optionen': ['Es ist reziprok', 'Es ist verlustlos', 'Es ist ein Zirkulator', 'Es ist antireziprok'], 'richtig': 0,
     'erklaerung': 'Symmetrisches $R$ heißt reziprok, wie beim Zweitor. Verlustlos wäre $R = -R^{\\mathrm T}$, und der Zirkulator ist gerade nicht reziprok.'},
    {'id': 'f17', 'thema': 't3', 'typ': 'reihenfolge', 'frage': 'Bring die Schritte in die richtige Reihenfolge: Eingangswiderstand eines Gyrators, der mit $R$ abgeschlossen ist.',
     'schritte': ['Gyratorgleichungen aufschreiben: $u_1 = -R_d i_2$, $u_2 = R_d i_1$', 'Abschluss einsetzen: $u_2 = -R\\,i_2$', '$i_2$ durch $i_1$ ausdrücken: $i_2 = -\\frac{R_d}{R} i_1$', 'In $u_1$ einsetzen: $u_1 = \\frac{R_d^2}{R} i_1$'],
     'erklaerung': 'Erst die Zweitorgleichungen, dann die Beschaltung, dann die Unbekannte eliminieren. So kommt $R_{\\text{ein}} = R_d^2/R$ heraus. Das Minus beim Abschluss kommt vom Zählpfeil: $i_2$ fließt ins Zweitor hinein.'},
    {'id': 'f18', 'thema': 't2', 'typ': 'wahrfalsch', 'frage': '$\\det A = -1$ bedeutet, dass das Zweitor reziprok ist.', 'richtig': False,
     'erklaerung': '$\\det A = -1$ heißt antireziprok, wie bei Gyrator und NIK. Reziprok ist $\\det A = +1$.'},
]
