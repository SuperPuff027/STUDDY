# Programmieren: Funktionen, call by reference, scanf, Kap. 6 (31.12., Block 1)
# Zahlen mit gcc nachgerechnet. Andere Beispiele als in den Skript-Aufgaben 06.01–06.05.

FOLIEN = [
    {'titel': 'Erst deklarieren, dann aufrufen', 'teile': [
        {'text': 'Der Compiler liest von oben nach unten. Steht die Definition unter `main`, braucht es oben eine Vorwärtsdeklaration:'},
        {'formel': r'\texttt{int doppelt(int a);}'},
        {'text': 'Jede Funktion darf nur einmal definiert sein. Zwei Funktionen mit gleichem Namen und anderen Parametertypen gibt es in C nicht.'},
    ]},
    {'titel': 'Argumente nach Position', 'teile': [
        {'text': 'Das erste Argument kommt in den ersten Parameter, egal wie die Variablen heißen.'},
        {'text': 'Bei `f(a, b)` mit `void f(int b, int a)` landet der Wert von `a` im Parameter `b`.'},
    ]},
    {'titel': 'Call by value', 'teile': [
        {'big': 'Die Funktion bekommt eine Kopie.'},
        {'text': 'Ändert sie ihren Parameter, bleibt die Variable des Aufrufers unverändert.'},
    ]},
    {'titel': 'Call by reference', 'teile': [
        {'text': 'Übergib die Adresse, dann kann die Funktion über den Zeiger die Originalvariable ändern:'},
        {'formel': r'\texttt{void setze(int *p) \{ *p = 7; \}} \qquad \texttt{setze(\&x);}'},
    ]},
    {'titel': '`scanf` braucht Adressen', 'teile': [
        {'liste': ['`int`: `scanf("%d", &x)`', '`double`: `scanf("%lf", &d)`, nicht `%f`', 'Zeichenkette: `scanf("%19s", s)`, ohne `&`, mit Breite für 20 Byte', '`%*d` liest, speichert aber nicht']},
        {'text': 'Rückgabewert: die Zahl der zugewiesenen Werte.'},
    ]},
    {'typ': 'falle', 'titel': 'Das Enter bleibt im Puffer', 'teile': [
        {'big': 'Nach `scanf("%d", …)` liegt das `\'\\n\'` noch im Eingabepuffer.'},
        {'text': 'Ein folgendes `scanf("%c", …)` liest genau dieses Zeichen. Abhilfe: `" %c"` mit Leerzeichen überspringt Leerraum.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {'zusammenfassung': '''- Parameter sind lokale Variablen der Funktion, mit den Argumenten initialisiert
- `return` liefert genau einen Wert; `void` heißt: kein Rückgabewert'''},
    't2': {'zusammenfassung': '''- Deklaration (Prototyp) `int f(int a);` macht die Funktion bekannt
- Definition mit Rumpf nur einmal
- Gleichnamige Funktionen mit anderen Parametern gibt es in C nicht; `_Generic` wählt per Makro nach Typ aus'''},
    't3': {'zusammenfassung': '''- Zuordnung nur nach Position, nicht nach Namen'''},
    't4': {'zusammenfassung': '''- Call by value: Kopie, Änderungen bleiben in der Funktion
- Call by reference: Adresse übergeben, in der Funktion mit `*p` dereferenzieren'''},
    't5': {'zusammenfassung': '''- `%d` `int`, `%hd` `short`, `%f` `float`, `%lf` `double`, `%s` Wort, `%c` Zeichen
- Immer Adressen übergeben, bei Arrays ist der Name schon die Adresse
- Breite bei `%s` = Puffergröße − 1
- `%*d` überliest einen Wert; Rückgabewert = Zahl der zugewiesenen Werte
- `" %c"` überspringt Leerzeichen und `'\\n'` im Puffer'''},
}

FRAGEN = [
    {'id': 'c1', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Welche Funktion liefert keinen Wert zurück?',
     'optionen': ['`void drucke(int x)`', '`int drucke(void)`', '`double drucke(int x)`', '`char drucke(void)`'], 'richtig': 0,
     'erklaerung': 'Der Rückgabetyp `void` heißt „kein Wert“. `void` in der Parameterliste heißt dagegen „keine Parameter“.'},
    {'id': 'c2', 'thema': 't2', 'typ': 'auswahl', 'frage': '`main` ruft `quadrat(3)` auf, die Definition von `quadrat` steht unter `main`. Was fehlt?',
     'optionen': ['eine Vorwärtsdeklaration über `main`', 'ein `return` in `main`', 'ein `#define quadrat`', 'nichts, das geht immer'], 'richtig': 0,
     'erklaerung': 'Der Compiler muss die Funktion kennen, bevor sie aufgerufen wird. Der Prototyp `int quadrat(int x);` oben reicht.'},
    {'id': 'c4', 'thema': 't3', 'typ': 'zahl', 'frage': '`int f(int x, int y) { return x - y; }` und `int x = 2, y = 9;` Welchen Wert hat `f(y, x)`?', 'richtig': 7, 'toleranz': 0,
     'erklaerung': 'Nach Position: Parameter `x` bekommt den Wert von `y` (9), Parameter `y` den von `x` (2). $9 - 2 = 7$.'},
    {'id': 'c5', 'thema': 't4', 'typ': 'zahl', 'frage': '`int dbl(int a) { a = a * 2; return a; }` und `int x = 3; dbl(x);` Welchen Wert hat `x` danach?', 'richtig': 3, 'toleranz': 0,
     'erklaerung': 'Call by value: `a` ist eine Kopie. Und der Rückgabewert wird nicht zugewiesen.'},
    {'id': 'c6', 'thema': 't4', 'typ': 'zahl', 'frage': '`void setze(int *p) { *p = 7; }` und `int x = 3; setze(&x);` Welchen Wert hat `x` danach?', 'richtig': 7, 'toleranz': 0,
     'erklaerung': 'Die Funktion bekommt die Adresse von `x` und schreibt über `*p` direkt in `x`.'},
    {'id': 'c7', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Eine Funktion soll zwei Variablen des Aufrufers vertauschen. Welcher Kopf passt?',
     'optionen': ['`void tausche(int *a, int *b)`', '`void tausche(int a, int b)`', '`int tausche(int a, int b)`', '`void tausche(int a, int *b)`'], 'richtig': 0,
     'erklaerung': 'Beide Variablen müssen geändert werden, also braucht die Funktion beide Adressen.'},
    {'id': 'c8', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Wie liest du einen `double` in `d` ein?',
     'optionen': ['`scanf("%lf", &d);`', '`scanf("%f", &d);`', '`scanf("%lf", d);`', '`scanf("%d", &d);`'], 'richtig': 0,
     'erklaerung': 'Bei `scanf` heißt `%f` `float` und `%lf` `double`. Und es braucht die Adresse `&d`.'},
    {'id': 'c9', 'thema': 't5', 'typ': 'auswahl', 'frage': '`char name[30];` Welcher Aufruf liest ein Wort sicher ein?',
     'optionen': ['`scanf("%29s", name);`', '`scanf("%30s", name);`', '`scanf("%s", &name[30]);`', '`scanf("%29s", &name);`'], 'richtig': 0,
     'erklaerung': 'Höchstens 29 Zeichen, damit Platz für `\'\\0\'` bleibt. Der Array-Name ist schon die Adresse des ersten Elements.'},
    {'id': 'c10', 'thema': 't5', 'typ': 'zahl', 'frage': '`int n, m; int r = sscanf("12 abc", "%d %d", &n, &m);` Welchen Wert hat `r`?', 'richtig': 1, 'toleranz': 0,
     'erklaerung': '`12` passt zu `%d`, `abc` nicht. Zugewiesen wurde ein Wert, also gibt die Funktion 1 zurück.'},
    {'id': 'c11', 'thema': 't5', 'typ': 'zahl', 'frage': '`sscanf("5 6 7", "%d %*d %d", &a, &b);` Welchen Wert hat `b`?', 'richtig': 7, 'toleranz': 0,
     'erklaerung': '`%*d` liest die 6, speichert sie aber nicht. `b` bekommt die 7.'},
    {'id': 'c12', 'thema': 't5', 'typ': 'wahrfalsch', 'frage': 'Nach `scanf("%d", &x);` und der Eingabe `5⏎` liegt noch `\'\\n\'` im Eingabepuffer.', 'richtig': True,
     'erklaerung': '`%d` liest nur die Ziffern. Das Enter bleibt liegen und wird von einem folgenden `%c` gelesen.'},
    {'id': 'c13', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Wie liest du nach einer Zahl ein einzelnes Zeichen, ohne das übrige Enter zu bekommen?',
     'optionen': ['`scanf(" %c", &c);`', '`scanf("%c", &c);`', '`scanf("%s", &c);`', '`scanf("%1c", c);`'], 'richtig': 0,
     'erklaerung': 'Das Leerzeichen im Formatstring überspringt beliebig viel Leerraum, auch `\'\\n\'`.'},
]
