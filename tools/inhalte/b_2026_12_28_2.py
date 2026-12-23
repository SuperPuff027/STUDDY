# Schaltungstheorie: Linearisierung und Kleinsignal (28.12., Block 2)
# Durchgehendes Beispiel: Quelle U0 = 6 V, R = 1 kΩ, Last i = a·u² mit a = 1 mA/V² (u ≥ 0).
# Arbeitspunkt: u + 1kΩ·a·u² = 6 V → u² + u − 6 = 0 → U = 2 V, I = 4 mA; G = 2aU = 4 mS, r = 250 Ω.

FOLIEN = [
    {'titel': 'Nichtlinear ist unbequem', 'teile': [
        {'text': 'Mit einer Diode oder einem Transistor gilt das Ohmsche Gesetz nicht mehr. Die Gleichungen werden nichtlinear.'},
        {'big': 'Der Trick: erst den Arbeitspunkt finden, dann dort eine Gerade anlegen.'},
    ]},
    {'titel': 'Der Arbeitspunkt', 'teile': [
        {'text': 'Schnittpunkt der Lastgeraden der Quelle mit der Kennlinie der Last.'},
        {'formel': r'u = U_0 - R\,i \quad\text{und}\quad i = a\,u^2'},
        {'formel': r'U_0 = 6\,\text{V},\; R = 1\,\text{k}\Omega,\; a = 1\,\tfrac{\text{mA}}{\text{V}^2} \;\Rightarrow\; U = 2\,\text{V},\; I = 4\,\text{mA}'},
    ]},
    {'titel': 'Stückweise linear: Ast raten, dann prüfen', 'teile': [
        {'bild': 'schaltbilder/ideale-diode.svg', 'alt': 'Kennlinie der idealen Diode'},
        {'liste': ['Ast annehmen, etwa „Diode leitet“: $u = 0$', 'lineare Schaltung lösen', 'prüfen: leitet verlangt $i \\ge 0$, sperrt verlangt $u \\le 0$', 'Widerspruch? Anderen Ast nehmen']},
    ]},
    {'titel': 'Die Tangente im Arbeitspunkt', 'teile': [
        {'formel': r'i_{\text{lin}} = I + G\,(u - U), \qquad G = \left.\frac{\mathrm d i}{\mathrm d u}\right|_{U}'},
        {'formel': r'G = 2aU = 4\,\text{mS}, \qquad r = \frac1G = 250\,\Omega'},
        {'text': 'Spannungsgesteuert: Stromquelle parallel zu $G$. Stromgesteuert: Spannungsquelle in Serie mit $R$.'},
    ]},
    {'titel': 'Kleinsignal: nur die Änderungen', 'teile': [
        {'formel': r'u = U + \Delta u, \qquad \Delta i = G\,\Delta u'},
        {'liste': ['nichtlineares Element → Kleinsignalwiderstand $r$', 'Konstantspannungsquelle → Kurzschluss', 'Konstantstromquelle → Leerlauf']},
        {'formel': r'\frac{\Delta u}{\Delta u_q} = \frac{r}{R + r} = \frac{250}{1250} = 0{,}2'},
    ]},
    {'titel': 'Diode und Zweitor', 'teile': [
        {'formel': r'G_D \approx \frac{I}{U_T}, \qquad U_T \approx 25\,\text{mV}'},
        {'text': 'Bei $I = 1\\,\\text{mA}$ ist $r_D = 25\\,\\Omega$.'},
        {'formel': r'\boldsymbol i_{\text{lin}} = \boldsymbol g(\boldsymbol U) + J\,(\boldsymbol u - \boldsymbol U), \qquad J = \frac{\partial \boldsymbol g}{\partial \boldsymbol u^{\mathrm T}}'},
        {'text': 'Beim Zweitor wird aus der Ableitung die Jacobi-Matrix.'},
    ]},
    {'typ': 'falle', 'titel': 'Gleichquellen bleiben nicht stehen', 'teile': [
        {'big': 'Im Kleinsignal-Ersatzschaltbild sind Konstantquellen Nullquellen.'},
        {'text': 'Konstante Spannung heißt $\\Delta u = 0$, also Kurzschluss. Konstanter Strom heißt $\\Delta i = 0$, also Leerlauf.'},
        {'text': 'Und die Steigung wird immer im Arbeitspunkt ausgewertet, nicht irgendwo.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {
        'zusammenfassung': '''Der Arbeitspunkt ist der Gleichanteil aller Größen, $(U, I)$. Er ist der Schnittpunkt von:

- **Lastgerade** der Quelle, z. B. $u = U_0 - R\\,i$
- **Kennlinie** der Last, z. B. $i = a\\,u^2$

Grafisch: beide Kurven zeichnen, Schnittpunkt ablesen. Rechnerisch: gleichsetzen.

Beispiel: $U_0 = 6\\,\\text{V}$, $R = 1\\,\\text{k}\\Omega$, $a = 1\\,\\text{mA/V}^2$:
$$u + 1\\,\\text{k}\\Omega \\cdot a u^2 = 6\\,\\text{V} \\;\\Rightarrow\\; u^2 + u - 6 = 0 \\;\\Rightarrow\\; U = 2\\,\\text{V},\\; I = 4\\,\\text{mA}$$
Die negative Lösung $u = -3\\,\\text{V}$ fällt weg, weil die Kennlinie nur für $u \\ge 0$ gilt.''',
        'karten': [('schaltungstheorie', 'Arbeitspunkt'), ('schaltungstheorie', 'Lastgerade (Lastlinie)')],
    },
    't2': {
        'zusammenfassung': '''Großsignal heißt: die ganzen Signale mit allen Nichtlinearitäten. Bei stückweise linearen Kennlinien probierst du die Äste durch:

1. Ast annehmen
2. Element durch die Gerade des Astes ersetzen und die lineare Schaltung lösen
3. Bedingung des Astes prüfen
4. bei Widerspruch den nächsten Ast nehmen

**Ideale Diode:** sperrt ($i = 0$, $u \\le 0$) oder leitet ($u = 0$, $i \\ge 0$).

**Konkaver Widerstand** $(G, U)$: gutes Diodenmodell, etwa $(\\infty, 0{,}7\\,\\text{V})$. Mit $U_0 = 5\\,\\text{V}$ und $R = 1\\,\\text{k}\\Omega$ ist $I = 4{,}3\\,\\text{mA}$.''',
        'bilder': ['schaltbilder/ideale-diode.svg'],
        'karten': [('schaltungstheorie', 'Ideale Diode'), ('schaltungstheorie', 'Stückweise lineare Kennlinie'), ('schaltungstheorie', 'Konkaver Widerstand'), ('schaltungstheorie', 'Großsignal-Analyse')],
    },
    't3': {
        'zusammenfassung': '''Ersetze die Kennlinie im Arbeitspunkt durch ihre Tangente:

$$i_{\\text{lin}} = I + G\\,(u - U), \\qquad G = \\left.\\frac{\\mathrm d i}{\\mathrm d u}\\right|_U$$

- spannungsgesteuert: Stromquelle $I - GU$ parallel zu $G$
- stromgesteuert: $u_{\\text{lin}} = r(I) - R I + R\\,i$, also Spannungsquelle in Serie mit $R$

Beispiel $i = a u^2$, $a = 1\\,\\text{mA/V}^2$, $U = 2\\,\\text{V}$: $G = 2aU = 4\\,\\text{mS}$, $r = 250\\,\\Omega$.

**Diode:** $G_D = \\frac{I_s}{U_T} e^{U/U_T} \\approx \\frac{I}{U_T}$ mit $U_T \\approx 25\\,\\text{mV}$.''',
        'karten': [('schaltungstheorie', 'Linearisierung'), ('schaltungstheorie', 'Linearisierung eines Eintors'), ('schaltungstheorie', 'Kleinsignalleitwert einer Diode')],
    },
    't4': {
        'zusammenfassung': '''Jede Größe ist Arbeitspunkt plus kleine Änderung: $u = U + \\Delta u$. Für die Änderungen gilt das lineare Gesetz $\\Delta i = G\\,\\Delta u$.

**Kleinsignal-Ersatzschaltbild:**
- nichtlineares Element → Kleinsignalwiderstand (Steigung im AP)
- Konstantspannungsquelle → Kurzschluss
- Konstantstromquelle → Leerlauf

Dann eine ganz normale lineare Schaltung lösen.

Beispiel: $U_0 + \\Delta u_q$, $R = 1\\,\\text{k}\\Omega$, Last mit $r = 250\\,\\Omega$. Spannungsteiler:
$$\\Delta u = \\Delta u_q \\cdot \\frac{r}{R + r} = 0{,}2\\,\\Delta u_q$$''',
        'bilder': ['schaltbilder/kleinsignal-diode.svg'],
        'karten': [('schaltungstheorie', 'Kleinsignal-Analyse'), ('schaltungstheorie', 'Kleinsignal-Ersatzschaltbild')],
    },
    't5': {
        'zusammenfassung': '''Bei einem nichtlinearen Zweitor $\\boldsymbol i = \\boldsymbol g(\\boldsymbol u)$ wird aus der Ableitung die Jacobi-Matrix:

$$\\boldsymbol i_{\\text{lin}} = \\boldsymbol g(\\boldsymbol U) + J\\,(\\boldsymbol u - \\boldsymbol U), \\qquad J = \\begin{bmatrix} \\frac{\\partial g_1}{\\partial u_1} & \\frac{\\partial g_1}{\\partial u_2} \\\\ \\frac{\\partial g_2}{\\partial u_1} & \\frac{\\partial g_2}{\\partial u_2} \\end{bmatrix}_{\\boldsymbol U}$$

$J$ ist die Kleinsignal-Leitwertsmatrix. Alles aus dem Zweitor-Block gilt für sie, etwa reziprok bei $J = J^{\\mathrm T}$.

Beispiel: $i_1 = K u_1^2$, $i_2 = K u_1 u_2$, $K = 1\\,\\text{mA/V}^2$, $\\boldsymbol U = (2\\,\\text{V}, 3\\,\\text{V})$:
$$J = K\\begin{bmatrix}2U_1 & 0\\\\ U_2 & U_1\\end{bmatrix} = \\begin{bmatrix}4 & 0\\\\ 3 & 2\\end{bmatrix}\\text{mS}$$''',
        'karten': [('schaltungstheorie', 'Linearisierung von Zweitoren'), ('schaltungstheorie', 'Jacobimatrix')],
    },
}

FRAGEN = [
    {'id': 'f1', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Wie findest du den Arbeitspunkt grafisch?',
     'optionen': ['Schnittpunkt von Lastgerade und Lastkennlinie', 'Nullstelle der Lastkennlinie', 'Steigung der Kennlinie im Ursprung', 'Schnittpunkt der Lastgeraden mit der $u$-Achse'], 'richtig': 0,
     'erklaerung': 'Die Lastgerade sagt, was die Quelle zulässt, die Kennlinie, was die Last zulässt. Nur der Schnittpunkt erfüllt beides.'},
    {'id': 'f2', 'thema': 't1', 'typ': 'zahl', 'frage': '$U_0 = 6\\,\\text{V}$, $R = 1\\,\\text{k}\\Omega$ in Serie, Last $i = a u^2$ mit $a = 1\\,\\text{mA/V}^2$ ($u \\ge 0$). Wie groß ist der Strom im Arbeitspunkt?', 'richtig': 4, 'toleranz': 0.01, 'einheit': 'mA',
     'erklaerung': '$u + u^2 = 6$ (mit $u$ in V) gibt $u^2 + u - 6 = 0$, also $U = 2\\,\\text{V}$ (die Lösung $-3\\,\\text{V}$ fällt weg). $I = a U^2 = 4\\,\\text{mA}$.'},
    {'id': 'f3', 'thema': 't2', 'typ': 'zahl', 'frage': '$U_0 = 5\\,\\text{V}$, $R = 1\\,\\text{k}\\Omega$, Diode als konkaver Widerstand $(\\infty, 0{,}7\\,\\text{V})$ in Durchlassrichtung. Wie groß ist der Strom?', 'richtig': 4.3, 'toleranz': 0.01, 'einheit': 'mA',
     'erklaerung': 'Die Diode leitet und hält $0{,}7\\,\\text{V}$. Am Widerstand liegen $4{,}3\\,\\text{V}$, also $I = 4{,}3\\,\\text{mA}$.'},
    {'id': 'f4', 'thema': 't2', 'typ': 'zahl', 'frage': 'Quelle $u_Q = -3\\,\\text{V}$, $R = 1\\,\\text{k}\\Omega$ und ideale Diode in Durchlassrichtung in Serie. Wie groß ist der Diodenstrom?', 'richtig': 0, 'toleranz': 0.001, 'einheit': 'mA',
     'erklaerung': 'Annahme „leitet“ gibt $i = -3\\,\\text{mA} < 0$: Widerspruch. Also sperrt die Diode, $i = 0$ und $u = -3\\,\\text{V} \\le 0$ passt.'},
    {'id': 'f5', 'thema': 't2', 'typ': 'reihenfolge', 'frage': 'Bring die Schritte in die richtige Reihenfolge: Schaltung mit idealer Diode lösen.',
     'schritte': ['Einen Ast annehmen, zum Beispiel „leitet“', 'Diode durch die Gerade des Astes ersetzen, hier Kurzschluss', 'Lineare Schaltung lösen', 'Bedingung des Astes prüfen, hier $i \\ge 0$', 'Bei Widerspruch den anderen Ast nehmen'],
     'erklaerung': 'Raten, rechnen, prüfen. Erst die Prüfung sagt, ob die Annahme stimmt.'},
    {'id': 'f6', 'thema': 't3', 'typ': 'zahl', 'frage': 'Kennlinie $i = a u^2$ mit $a = 2\\,\\text{mA/V}^2$, Arbeitspunkt $U = 3\\,\\text{V}$. Wie groß ist der Kleinsignalleitwert $G$?', 'richtig': 12, 'toleranz': 0.01, 'einheit': 'mS',
     'erklaerung': '$G = \\frac{\\mathrm d i}{\\mathrm d u}\\big|_U = 2aU = 2 \\cdot 2 \\cdot 3\\,\\text{mS} = 12\\,\\text{mS}$.'},
    {'id': 'f7', 'thema': 't3', 'typ': 'zahl', 'frage': 'Kennlinie $i = a u^2$ mit $a = 1\\,\\text{mA/V}^2$, linearisiert bei $U = 2\\,\\text{V}$. Welchen Strom liefert die Tangente bei $u = 2{,}1\\,\\text{V}$?', 'richtig': 4.4, 'toleranz': 0.001, 'einheit': 'mA',
     'erklaerung': '$I = 4\\,\\text{mA}$, $G = 2aU = 4\\,\\text{mS}$. $i_{\\text{lin}} = 4\\,\\text{mA} + 4\\,\\text{mS} \\cdot 0{,}1\\,\\text{V} = 4{,}4\\,\\text{mA}$. Die echte Kennlinie gäbe $4{,}41\\,\\text{mA}$.'},
    {'id': 'f8', 'thema': 't3', 'typ': 'zahl', 'frage': 'Eine Diode führt im Arbeitspunkt $I = 2\\,\\text{mA}$, $U_T = 25\\,\\text{mV}$. Wie groß ist ihr Kleinsignalwiderstand?', 'richtig': 12.5, 'toleranz': 0.01, 'einheit': '$\\Omega$',
     'erklaerung': '$r_D = \\frac{U_T}{I} = \\frac{25\\,\\text{mV}}{2\\,\\text{mA}} = 12{,}5\\,\\Omega$.'},
    {'id': 'f9', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Wie sieht die Ersatzschaltung eines stromgesteuerten Eintors nach der Linearisierung aus?',
     'optionen': ['Spannungsquelle in Serie mit $R$', 'Stromquelle parallel zu $G$', 'Nur ein Widerstand $R$', 'Ideale Diode in Serie mit $R$'], 'richtig': 0,
     'erklaerung': '$u_{\\text{lin}} = r(I) - R I + R\\,i$: konstanter Anteil plus $R\\,i$. Spannungsgesteuert gäbe die Stromquelle parallel zu $G$.'},
    {'id': 'f10', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Was wird im Kleinsignal-Ersatzschaltbild aus einer Konstantspannungsquelle?',
     'optionen': ['Kurzschluss', 'Leerlauf', 'Bleibt unverändert', 'Widerstand $R_i$'], 'richtig': 0,
     'erklaerung': 'Konstante Spannung heißt $\\Delta u = 0$, das ist ein Kurzschluss.'},
    {'id': 'f11', 'thema': 't4', 'typ': 'wahrfalsch', 'frage': 'Im Kleinsignal-Ersatzschaltbild wird eine Konstantstromquelle durch einen Leerlauf ersetzt.', 'richtig': True,
     'erklaerung': 'Konstanter Strom heißt $\\Delta i = 0$, also Leerlauf.'},
    {'id': 'f12', 'thema': 't4', 'typ': 'zahl', 'frage': '$U_0 + \\Delta u_q$ über $R = 1\\,\\text{k}\\Omega$ an einer Last mit Kleinsignalwiderstand $r = 250\\,\\Omega$. Wie groß ist $\\Delta u / \\Delta u_q$ an der Last?', 'richtig': 0.2, 'toleranz': 0.001,
     'erklaerung': 'Kleinsignal: $U_0$ fällt weg, übrig bleibt ein Spannungsteiler. $\\frac{r}{R + r} = \\frac{250}{1250} = 0{,}2$.'},
    {'id': 'f13', 'thema': 't4', 'typ': 'reihenfolge', 'frage': 'Bring die Schritte der Kleinsignalanalyse in die richtige Reihenfolge.',
     'schritte': ['Arbeitspunkt mit der Großsignalanalyse bestimmen', 'Steigung jedes nichtlinearen Elements im Arbeitspunkt berechnen', 'Konstantquellen durch Nullquellen ersetzen', 'Lineares Kleinsignal-Netzwerk lösen'],
     'erklaerung': 'Ohne Arbeitspunkt keine Steigung, ohne Steigung kein Ersatzschaltbild.'},
    {'id': 'f14', 'thema': 't5', 'typ': 'zahl', 'frage': 'Zweitor $i_1 = K u_1^2$, $i_2 = K u_1 u_2$ mit $K = 1\\,\\text{mA/V}^2$, Arbeitspunkt $U_1 = 2\\,\\text{V}$, $U_2 = 3\\,\\text{V}$. Wie groß ist $J_{21} = \\partial i_2 / \\partial u_1$?', 'richtig': 3, 'toleranz': 0.01, 'einheit': 'mS',
     'erklaerung': '$\\frac{\\partial (K u_1 u_2)}{\\partial u_1} = K u_2 = 3\\,\\text{mS}$ im Arbeitspunkt.'},
    {'id': 'f15', 'thema': 't5', 'typ': 'zahl', 'frage': 'Gleiches Zweitor ($i_1 = K u_1^2$, $i_2 = K u_1 u_2$, $K = 1\\,\\text{mA/V}^2$, $\\boldsymbol U = (2\\,\\text{V}, 3\\,\\text{V})$). Wie groß ist $J_{11}$?', 'richtig': 4, 'toleranz': 0.01, 'einheit': 'mS',
     'erklaerung': '$\\frac{\\partial (K u_1^2)}{\\partial u_1} = 2 K U_1 = 4\\,\\text{mS}$.'},
    {'id': 'f16', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Was ist die Jacobi-Matrix eines spannungsgesteuerten nichtlinearen Zweitors im Arbeitspunkt?',
     'optionen': ['Die Kleinsignal-Leitwertsmatrix', 'Die Kleinsignal-Kettenmatrix', 'Die Widerstandsmatrix im Ursprung', 'Die Großsignal-Leitwertsmatrix'], 'richtig': 0,
     'erklaerung': '$J = \\partial \\boldsymbol g / \\partial \\boldsymbol u^{\\mathrm T}$ verknüpft $\\Delta \\boldsymbol i$ mit $\\Delta \\boldsymbol u$, genau wie $G$ beim linearen Zweitor.'},
]
