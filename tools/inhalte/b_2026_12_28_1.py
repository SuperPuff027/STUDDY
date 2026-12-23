# Analysis: Induktion, Supremum, komplexe Zahlen (28.12., Block 1)
# Die Altklausuraufgaben dieses Blocks liegen nur im Altklausurenheft vor; die Abfragen nutzen eigene Zahlen.

FOLIEN = [
    {'titel': 'Induktion ist eine Dominokette', 'teile': [
        {'liste': ['**Anfang:** Die Aussage stimmt für $n = 1$.', '**Annahme:** Sie stimmt für ein festes $n$.', '**Schritt:** Daraus folgt sie für $n + 1$.']},
        {'big': 'Im Schritt muss die Annahme sichtbar vorkommen.'},
    ]},
    {'titel': 'Ein Schritt zum Mitlesen', 'teile': [
        {'formel': r'\sum_{k=1}^{n} (2k-1) = n^2'},
        {'formel': r'\sum_{k=1}^{n+1} (2k-1) = \underbrace{n^2}_{\text{Annahme}} + (2n+1) = (n+1)^2'},
        {'text': 'Summe für $n+1$ aufspalten: die ersten $n$ Glieder plus das neue. Dann die Annahme einsetzen.'},
    ]},
    {'titel': 'Supremum: die kleinste obere Schranke', 'teile': [
        {'formel': r'M = \Big\{1 - \tfrac1n : n \in \mathbb N\Big\}'},
        {'text': '$\\sup M = 1$, aber $1 \\notin M$. Also gibt es kein Maximum.'},
        {'text': '$\\inf M = 0 = \\min M$, denn $n = 1$ liefert die $0$.'},
        {'big': 'Liegt das Supremum in der Menge, ist es das Maximum.'},
    ]},
    {'titel': 'Komplexe Zahlen zwei Mal', 'teile': [
        {'bild': 'schaltbilder/an-polardarstellung.svg', 'alt': 'Polardarstellung'},
        {'formel': r'z = a + bi = r\,e^{i\varphi}, \quad r = \sqrt{a^2+b^2}'},
        {'text': 'Addieren geht kartesisch, Multiplizieren und Potenzieren polar.'},
    ]},
    {'titel': 'Rechnen', 'teile': [
        {'formel': r'(2+i)(1-3i) = 2 - 6i + i - 3i^2 = 5 - 5i'},
        {'formel': r'\frac{z}{w} = \frac{z\,\bar w}{|w|^2}'},
        {'text': 'Beim Teilen mit dem konjugierten Nenner erweitern. Dann ist der Nenner reell.'},
    ]},
    {'titel': 'Potenzen und Wurzeln', 'teile': [
        {'formel': r'\big(r e^{i\varphi}\big)^n = r^n e^{in\varphi}'},
        {'formel': r'(1+i)^8 = (\sqrt2)^8\, e^{i\,2\pi} = 16'},
        {'text': '$z^n = w$ hat für $w \\ne 0$ genau $n$ Lösungen. Sie liegen als regelmäßiges $n$-Eck auf einem Kreis.'},
        {'formel': r'z_k = \sqrt[n]{|w|}\; e^{\,i\frac{\varphi + 2\pi k}{n}}, \quad k = 0, \ldots, n-1'},
    ]},
    {'typ': 'falle', 'titel': 'arctan kennt den Quadranten nicht', 'teile': [
        {'formel': r'\arg(-1+i) = \tfrac{3\pi}{4}, \;\text{nicht}\; \arctan(-1) = -\tfrac{\pi}{4}'},
        {'big': 'Erst die Zahl skizzieren, dann den Winkel ablesen.'},
        {'text': 'Mit $\\varphi = \\pm\\arccos\\frac{a}{r}$ (Vorzeichen von $b$) bist du auf der sicheren Seite.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {
        'zusammenfassung': '''Drei Teile, sauber getrennt:

- **Induktionsanfang:** Aussage für das kleinste $n$ nachrechnen
- **Induktionsannahme:** Aussage gilt für ein festes $n$
- **Induktionsschritt:** linke Seite für $n + 1$ hinschreiben, auf den Fall $n$ zurückführen, Annahme einsetzen, bis die rechte Seite für $n + 1$ dasteht

Beispiel: $\\sum_{k=1}^{n}(2k-1) = n^2$. Schritt: $\\sum_{k=1}^{n+1}(2k-1) = n^2 + (2n+1) = (n+1)^2$.

**Teilbarkeit:** $A(n+1) = c \\cdot A(n) + \\text{Rest}$, und der Rest ist durch $m$ teilbar.

**Zweistufige Rekursion:** zwei Anfangswerte prüfen, Annahme für $n-1$ und $n$.

Der Schritt muss für jedes $n$ ab dem Anfang funktionieren, auch für das kleinste.''',
        'karten': [('analysis-1', 'Vollständige Induktion'), ('analysis-1', 'Teilbarkeit per Induktion'), ('analysis-1', 'Induktion bei zweistufiger Rekursion'), ('analysis-1', 'Typischer Induktionsfehler')],
    },
    't2': {
        'zusammenfassung': '''- **Obere Schranke:** $s \\ge x$ für alle $x \\in M$
- **Supremum** $\\sup M$: die kleinste obere Schranke. Jede nichtleere, nach oben beschränkte Menge in $\\mathbb R$ hat eines.
- **Maximum:** $\\max M = \\sup M$, falls $\\sup M \\in M$
- Infimum und Minimum entsprechend nach unten

**Vorgehen:**
1. Kandidaten raten (Intervallgrenzen, Grenzwerte, erste Glieder)
2. zeigen, dass er eine Schranke ist
3. zeigen, dass es keine bessere gibt, oft per Widerspruch
4. prüfen, ob er in $M$ liegt

Beispiel: $M = (0, 1]$ hat $\\max M = 1$ und $\\inf M = 0$, aber kein Minimum.''',
        'karten': [('analysis-1', 'Supremum und Maximum'), ('analysis-1', 'Infimum und Minimum'), ('analysis-1', 'Beschränkte Menge')],
    },
    't3': {
        'zusammenfassung': '''Für $z = a + bi$:

- $\\operatorname{Re} z = a$, $\\operatorname{Im} z = b$ (ohne $i$), $\\bar z = a - bi$
- $|z| = \\sqrt{a^2 + b^2}$, $z\\bar z = |z|^2$
- Teilen: $\\frac{z}{w} = \\frac{z\\bar w}{|w|^2}$
- Beträge: $|zw| = |z|\\,|w|$, $\\left|\\frac zw\\right| = \\frac{|z|}{|w|}$

**Polar:** $z = r e^{i\\varphi}$ mit $r = |z|$ und $\\varphi \\in (-\\pi, \\pi]$:

$$\\varphi = \\arccos\\frac{a}{r} \\text{ für } b \\ge 0, \\qquad \\varphi = -\\arccos\\frac{a}{r} \\text{ für } b < 0$$

Zurück: $a = r\\cos\\varphi$, $b = r\\sin\\varphi$. Beispiel: $2e^{i\\pi/3} = 1 + \\sqrt3\\, i$.''',
        'bilder': ['schaltbilder/an-polardarstellung.svg'],
        'karten': [('analysis-1', 'Realteil, Imaginärteil, Konjugation, Betrag'), ('analysis-1', 'Division komplexer Zahlen'), ('analysis-1', 'Polardarstellung'), ('analysis-1', 'Betrag eines Quotienten')],
    },
    't4': {
        'zusammenfassung': '''**Multiplizieren:** Beträge multiplizieren, Winkel addieren.

**Potenz (Moivre):**
$$\\big(r e^{i\\varphi}\\big)^n = r^n e^{in\\varphi}$$
Beispiel: $(1-i)^6 = (\\sqrt2)^6 e^{-i\\,6\\pi/4} = 8\\,e^{-i\\,3\\pi/2} = 8i$.

**Wurzeln:** $z^n = w = |w|\\,e^{i\\varphi}$ hat die $n$ Lösungen
$$z_k = \\sqrt[n]{|w|}\\; e^{\\,i\\frac{\\varphi + 2\\pi k}{n}}, \\quad k = 0, \\ldots, n-1$$
Sie bilden ein regelmäßiges $n$-Eck. Für $n \\ge 2$ ist ihre Summe 0.

Einheitswurzeln für $n = 4$: $1, i, -1, -i$.''',
        'karten': [('analysis-1', 'Multiplikation in Polardarstellung'), ('analysis-1', 'Potenz einer komplexen Zahl'), ('analysis-1', 'Einheitswurzeln'), ('analysis-1', 'Quadratische Gleichung')],
    },
}

FRAGEN = [
    {'id': 'f1', 'thema': 't1', 'typ': 'reihenfolge', 'frage': 'Bring die Teile eines Induktionsbeweises in die richtige Reihenfolge.',
     'schritte': ['Aussage für $n = 1$ nachrechnen', 'Annehmen, dass die Aussage für ein festes $n$ gilt', 'Linke Seite für $n + 1$ hinschreiben und auf den Fall $n$ zurückführen', 'Annahme einsetzen und zur rechten Seite für $n + 1$ umformen'],
     'erklaerung': 'Anfang, Annahme, Schritt. Im Schritt wird die Annahme benutzt, sonst ist es kein Induktionsbeweis.'},
    {'id': 'f2', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Du zeigst $\\sum_{k=1}^{n}(2k-1) = n^2$. Was kommt im Schritt $n \\to n+1$ zur Summe dazu?',
     'optionen': ['$2n + 1$', '$2n - 1$', '$2n + 3$', '$n + 1$'], 'richtig': 0,
     'erklaerung': 'Das neue Glied ist $2(n+1) - 1 = 2n + 1$. Mit der Annahme: $n^2 + 2n + 1 = (n+1)^2$.'},
    {'id': 'f3', 'thema': 't1', 'typ': 'zahl', 'frage': 'Wie groß ist $\\sum_{k=1}^{7}(2k-1)$?', 'richtig': 49, 'toleranz': 0,
     'erklaerung': '$1 + 3 + 5 + 7 + 9 + 11 + 13 = 49 = 7^2$.'},
    {'id': 'f4', 'thema': 't1', 'typ': 'wahrfalsch', 'frage': 'Beim „Alle Tiere sind Elefanten“-Beweis versagt der Induktionsschritt von $n = 1$ auf $n = 2$.', 'richtig': True,
     'erklaerung': 'Bei zwei Tieren überlappen „die ersten $n$“ und „die letzten $n$“ nicht. Der Schritt muss auch für das kleinste $n$ funktionieren.'},
    {'id': 'f5', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Was gilt für $M = \\{1 - \\frac1n : n \\in \\mathbb N\\}$?',
     'optionen': ['$\\sup M = 1$, kein Maximum', '$\\max M = 1$', '$\\sup M = 1$ und $\\inf M$ existiert nicht', '$M$ ist nach oben unbeschränkt'], 'richtig': 0,
     'erklaerung': 'Alle Glieder sind kleiner als 1 und kommen 1 beliebig nahe. Also $\\sup M = 1 \\notin M$. Das Infimum ist $0 = \\min M$ (bei $n = 1$).'},
    {'id': 'f6', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Welche Aussage stimmt für $M = (0, 1]$?',
     'optionen': ['$\\max M = 1$, $\\inf M = 0$, kein Minimum', '$\\max M = 1$, $\\min M = 0$', 'kein Maximum, $\\inf M = 0$', '$\\sup M = 1$, kein Maximum'], 'richtig': 0,
     'erklaerung': '$1$ gehört zu $M$, ist also Maximum. $0$ ist die größte untere Schranke, gehört aber nicht dazu.'},
    {'id': 'f7', 'thema': 't2', 'typ': 'wahrfalsch', 'frage': 'Jede nichtleere, nach oben beschränkte Teilmenge von $\\mathbb R$ hat ein Supremum in $\\mathbb R$.', 'richtig': True,
     'erklaerung': 'Das ist die Vollständigkeit von $\\mathbb R$. In $\\mathbb Q$ gilt das nicht: $\\{x \\in \\mathbb Q : x^2 < 2\\}$ hat dort kein Supremum.'},
    {'id': 'f8', 'thema': 't2', 'typ': 'wahrfalsch', 'frage': 'Jede nach oben beschränkte Menge hat ein Maximum.', 'richtig': False,
     'erklaerung': 'Nur das Supremum existiert immer. Ein Maximum gibt es nur, wenn es in der Menge liegt, siehe $(0, 1)$.'},
    {'id': 'f9', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Wie viel ist $(2+i)(1-3i)$?',
     'optionen': ['$5 - 5i$', '$-1 - 5i$', '$2 - 3i$', '$5 + 5i$'], 'richtig': 0,
     'erklaerung': '$2 - 6i + i - 3i^2 = 2 - 5i + 3 = 5 - 5i$, denn $i^2 = -1$.'},
    {'id': 'f10', 'thema': 't3', 'typ': 'zahl', 'frage': 'Wie groß ist $|-5 + 12i|$?', 'richtig': 13, 'toleranz': 0,
     'erklaerung': '$\\sqrt{25 + 144} = \\sqrt{169} = 13$.'},
    {'id': 'f11', 'thema': 't3', 'typ': 'zahl', 'frage': 'Wie groß ist $\\operatorname{Im}\\dfrac{2+3i}{1-i}$?', 'richtig': 2.5, 'toleranz': 0.001,
     'erklaerung': 'Mit $1 + i$ erweitern: $\\frac{(2+3i)(1+i)}{2} = \\frac{2 + 2i + 3i - 3}{2} = \\frac{-1 + 5i}{2}$. Imaginärteil $2{,}5$, ohne $i$.'},
    {'id': 'f12', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Welches Argument in $(-\\pi, \\pi]$ hat $z = -1 + i$?',
     'optionen': ['$\\frac{3\\pi}{4}$', '$-\\frac{\\pi}{4}$', '$\\frac{\\pi}{4}$', '$-\\frac{3\\pi}{4}$'], 'richtig': 0,
     'erklaerung': '$z$ liegt im zweiten Quadranten. $\\arctan(-1) = -\\frac\\pi4$ wäre der falsche Quadrant. Mit $\\arccos\\frac{-1}{\\sqrt2} = \\frac{3\\pi}{4}$ und $b > 0$ passt es.'},
    {'id': 'f13', 'thema': 't3', 'typ': 'zahl', 'frage': 'Schreib $2e^{i\\pi/3}$ kartesisch. Wie groß ist der Imaginärteil? (auf 2 Nachkommastellen)', 'richtig': 1.732, 'toleranz': 0.01,
     'erklaerung': '$2\\cos\\frac\\pi3 + 2i\\sin\\frac\\pi3 = 1 + \\sqrt3\\, i$. $\\sqrt3 \\approx 1{,}73$.'},
    {'id': 'f14', 'thema': 't4', 'typ': 'zahl', 'frage': 'Wie viel ist $(1+i)^8$?', 'richtig': 16, 'toleranz': 0,
     'erklaerung': '$1 + i = \\sqrt2\\, e^{i\\pi/4}$. Also $(\\sqrt2)^8 e^{i\\,2\\pi} = 16 \\cdot 1 = 16$.'},
    {'id': 'f15', 'thema': 't4', 'typ': 'zahl', 'frage': 'Wie groß ist $\\operatorname{Im}\\big((1-i)^6\\big)$?', 'richtig': 8, 'toleranz': 0,
     'erklaerung': '$1 - i = \\sqrt2\\, e^{-i\\pi/4}$. $(\\sqrt2)^6 = 8$, Winkel $-\\frac{6\\pi}{4} = -\\frac{3\\pi}{2}$, das entspricht $\\frac\\pi2$. Ergebnis $8i$.'},
    {'id': 'f16', 'thema': 't4', 'typ': 'zahl', 'frage': 'Wie viele verschiedene Lösungen hat $z^5 = 1 + i$ in $\\mathbb C$?', 'richtig': 5, 'toleranz': 0,
     'erklaerung': '$z^n = w$ mit $w \\ne 0$ hat genau $n$ Lösungen. Sie liegen als regelmäßiges Fünfeck auf dem Kreis mit Radius $\\sqrt[10]{2}$.'},
    {'id': 'f17', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Was ist die Summe aller Lösungen von $z^3 = 8$?',
     'optionen': ['$0$', '$2$', '$6$', '$8$'], 'richtig': 0,
     'erklaerung': 'Die Lösungen $2,\\; 2e^{2\\pi i/3},\\; 2e^{4\\pi i/3}$ bilden ein gleichseitiges Dreieck um den Ursprung. Ihre Summe ist 0.'},
    {'id': 'f18', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Was passiert beim Multiplizieren zweier komplexer Zahlen in Polardarstellung?',
     'optionen': ['Beträge multiplizieren, Winkel addieren', 'Beträge addieren, Winkel multiplizieren', 'Beträge und Winkel multiplizieren', 'Beträge multiplizieren, Winkel bleiben gleich'], 'richtig': 0,
     'erklaerung': '$r e^{i\\varphi} \\cdot s e^{i\\psi} = rs\\, e^{i(\\varphi + \\psi)}$. Deshalb sind Potenzen polar so einfach.'},
]
