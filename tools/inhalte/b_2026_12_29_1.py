# Programmieren: Funktionen und Programmaufbau, Kap. 2–4 (29.12., Block 1)
# Zahlen mit gcc nachgerechnet. Andere Werte als in den Skript-Aufgaben 04.05–04.08.

FOLIEN = [
    {'titel': 'Vom Speicher in die CPU', 'teile': [
        {'liste': ['**SSD:** behält Programme und Daten ohne Strom', '**DRAM:** Arbeitsspeicher, flüchtig; je 8 Bit haben eine Adresse', '**Register:** wenige, schnelle SRAM-Speicher direkt in der CPU']},
        {'text': 'Ein Programm wird erst in den Arbeitsspeicher geladen, dann Befehl für Befehl ausgeführt.'},
    ]},
    {'titel': 'Betriebssystem und Shell', 'teile': [
        {'text': 'Preemptives Multitasking: Das Betriebssystem unterbricht Prozesse und wechselt zwischen ihnen.'},
        {'text': 'Programme laufen im **User Mode**. Nur der Kernel darf im **Kernel Mode** direkt auf die Hardware zugreifen.'},
        {'liste': ['`pwd` aktuelles Verzeichnis', '`cd` Verzeichnis wechseln', '`ls` Inhalt anzeigen', '`exit` Shell beenden']},
    ]},
    {'titel': 'Vom Quelltext zum Programm', 'teile': [
        {'liste': ['**Präprozessor:** `#include`, `#define`, Kommentare raus', '**Compiler:** Syntax und Semantik prüfen, Maschinencode erzeugen', '**Linker:** Objektdateien und Bibliotheken zu einer ausführbaren Datei', '**Loader:** lädt das Programm zum Start in den Speicher']},
        {'text': 'Übersetzen und starten: `clang -o p p.c`, dann `./p`.'},
    ]},
    {'titel': 'git im Praktikum', 'teile': [
        {'liste': ['`git clone …` einmal herunterladen', '`git add .` Änderungen vormerken', '`git commit -m "…"` Stand festhalten', '`git pull --rebase` Neues vom Server holen']},
    ]},
    {'titel': 'Eine Funktion', 'teile': [
        {'formel': r'\texttt{Rückgabetyp Name(Parameterliste) \{ Rumpf \}}'},
        {'text': 'Die Funktion ist eine Black Box: Parameter rein, Rückgabewert raus. `main` ist der Einstieg, ihr Rückgabewert geht an die Shell; 0 heißt Erfolg.'},
    ]},
    {'titel': '`printf` lesen', 'teile': [
        {'formel': r'\texttt{\%[Flags][Breite][.Genauigkeit][Länge]Umwandlung}'},
        {'liste': ['`%d` `%u` `%x` `%o` `%c` `%s` `%f` `%e` `%p` `%zu`', 'Länge: `hh` `h` `l` `ll`', 'Flags: `-` linksbündig, `0` mit Nullen, `+` Vorzeichen, `#` Präfix']},
    ]},
    {'typ': 'falle', 'titel': 'Platzhalter und Typ müssen passen', 'teile': [
        {'big': '`%d` für einen `double` gibt Unsinn aus, keinen Fehler.'},
        {'text': 'Und ein `%` in der Ausgabe schreibt man `%%`, einen Backslash `\\\\`, ein Anführungszeichen `\\"`.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {'zusammenfassung': '''- SSD: dauerhaft. DRAM: flüchtig, Kondensatoren, muss aufgefrischt werden
- Jede adressierbare Einheit im DRAM ist 8 Bit groß, die Adressen beginnen bei 0
- Register: wenige (z. B. 32), SRAM, viel schneller als DRAM
- Betriebssystem: preemptives Multitasking, User Mode und Kernel Mode'''},
    't2': {'zusammenfassung': '''- Präprozessor: `#include`, `#define`, Kommentare entfernen, Zeilen spleißen
- Compiler: lexikalische, syntaktische (Parser) und semantische Analyse, Codeerzeugung
- Linker: Objektdateien und Bibliotheken zusammenfügen, Loader lädt beim Start
- `clang -o p p.c` übersetzt, `./p` startet'''},
    't3': {'zusammenfassung': '''- Shell: `pwd`, `cd`, `ls`, `exit`; Built-ins laufen in der Shell selbst, externe Programme als eigener Prozess
- git: `clone`, `add`, `commit -m`, `pull --rebase`'''},
    't4': {'zusammenfassung': '''- Kopf: Rückgabetyp, Name, Parameterliste. Rumpf in geschweiften Klammern
- `return` beendet die Funktion und liefert den Wert
- `main` liefert einen `int` an die Shell, 0 bedeutet Erfolg'''},
    't5': {'zusammenfassung': '''- Platzhalter: `%[Flags][Breite][.Genauigkeit][Länge]Umwandlung`
- `%5d` mindestens 5 Zeichen breit, `%-5d` linksbündig, `%05d` mit Nullen
- `%.3f` drei Nachkommastellen, `%.2s` höchstens 2 Zeichen
- Escapes: `\\n`, `\\t`, `\\\\`, `\\"`, `%%`
- Kommentare: `/* … */` und `// …`'''},
}

FRAGEN = [
    {'id': 'p1', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Welcher Speicher verliert seinen Inhalt ohne Versorgungsspannung?',
     'optionen': ['DRAM (Arbeitsspeicher)', 'SSD', 'beide nicht', 'nur die Register nicht'], 'richtig': 0,
     'erklaerung': 'DRAM speichert Ladung in Kondensatoren und ist flüchtig. Die SSD behält Programme und Daten dauerhaft.'},
    {'id': 'p2', 'thema': 't1', 'typ': 'zahl', 'frage': 'Wie viele Bit hat eine adressierbare Einheit im Arbeitsspeicher?', 'richtig': 8, 'toleranz': 0,
     'erklaerung': 'Je 8 Bit (ein Byte) bekommen eine eigene Adresse, beginnend bei 0.'},
    {'id': 'p3', 'thema': 't1', 'typ': 'wahrfalsch', 'frage': 'Ein Zugriff auf ein Register ist schneller als ein Zugriff auf den DRAM.', 'richtig': True,
     'erklaerung': 'Register sind wenige, in schneller SRAM-Technik und direkt neben den Recheneinheiten.'},
    {'id': 'p4', 'thema': 't1', 'typ': 'auswahl', 'frage': 'In welchem Modus läuft ein normales Anwenderprogramm?',
     'optionen': ['User Mode', 'Kernel Mode', 'Bare Metal', 'Real Mode'], 'richtig': 0,
     'erklaerung': 'Anwenderprogramme laufen mit eingeschränkten Rechten im User Mode. Für Hardwarezugriffe wechselt das Betriebssystem in den Kernel Mode.'},
    {'id': 'p5', 'thema': 't2', 'typ': 'reihenfolge', 'frage': 'Bring die Stationen vom Quelltext zum laufenden Programm in die richtige Reihenfolge.',
     'schritte': ['Präprozessor', 'Compiler', 'Linker', 'Loader'],
     'erklaerung': 'Erst wird der Text vorverarbeitet, dann übersetzt, dann zu einer ausführbaren Datei gebunden. Der Loader lädt sie beim Start.'},
    {'id': 'p6', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Wer verarbeitet `#include <stdio.h>`?',
     'optionen': ['der Präprozessor', 'der Linker', 'der Loader', 'die Shell'], 'richtig': 0,
     'erklaerung': 'Zeilen mit `#` sind Präprozessor-Anweisungen. `#include` fügt den Inhalt der Header-Datei ein.'},
    {'id': 'p7', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Der Compiler meldet keinen Fehler, aber es kommt „undefined reference to …“. Wer meldet das?',
     'optionen': ['der Linker', 'der Präprozessor', 'der Parser', 'der Loader'], 'richtig': 0,
     'erklaerung': 'Der Linker sucht die Definitionen aller verwendeten Funktionen. Fehlt eine, bricht er mit „undefined reference“ ab.'},
    {'id': 'p8', 'thema': 't3', 'typ': 'auswahl', 'frage': 'Mit welchem Befehl gibst du das aktuelle Verzeichnis aus?',
     'optionen': ['`pwd`', '`cd`', '`ls`', '`exit`'], 'richtig': 0,
     'erklaerung': '`pwd` = print working directory. `ls` zeigt den Inhalt, `cd` wechselt das Verzeichnis.'},
    {'id': 'p9', 'thema': 't3', 'typ': 'reihenfolge', 'frage': 'Bring die git-Schritte in die richtige Reihenfolge, um eine bearbeitete Aufgabe festzuhalten.',
     'schritte': ['`git pull --rebase`', 'Datei bearbeiten', '`git add .`', '`git commit -m "…"`'],
     'erklaerung': 'Erst den neuesten Stand holen, dann ändern, die Änderungen vormerken und mit einer Nachricht festhalten.'},
    {'id': 'p10', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Was bedeutet der Rückgabewert 0 von `main`?',
     'optionen': ['Das Programm ist erfolgreich beendet', 'Ein Fehler ist aufgetreten', 'Das Programm läuft weiter', 'Nichts, er wird ignoriert'], 'richtig': 0,
     'erklaerung': 'Der Wert geht an die Shell. 0 steht für Erfolg, jeder andere Wert für einen Fehler.'},
    {'id': 'p11', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Welcher Funktionskopf passt zu „nimmt zwei ganze Zahlen und liefert eine Kommazahl“?',
     'optionen': ['`double f(int a, int b)`', '`int f(double a, double b)`', '`void f(int a, int b)`', '`double f(int a, b)`'], 'richtig': 0,
     'erklaerung': 'Der Rückgabetyp steht vorne, jeder Parameter braucht seinen eigenen Typ.'},
    {'id': 'p12', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Was gibt `printf("[%5d]", 42);` aus?',
     'optionen': ['`[   42]`', '`[42   ]`', '`[00042]`', '`[42]`'], 'richtig': 0,
     'erklaerung': 'Breite 5, rechtsbündig mit Leerzeichen aufgefüllt. `%-5d` wäre linksbündig, `%05d` mit Nullen.'},
    {'id': 'p13', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Was gibt `printf("[%.3f]", 2.5);` aus?',
     'optionen': ['`[2.500]`', '`[2.5]`', '`[  2.5]`', '`[2.50]`'], 'richtig': 0,
     'erklaerung': 'Die Genauigkeit `.3` legt bei Gleitkommazahlen die Zahl der Nachkommastellen fest.'},
    {'id': 'p14', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Was gibt `printf("%x", 255);` aus?',
     'optionen': ['`ff`', '`255`', '`0xff`', '`377`'], 'richtig': 0,
     'erklaerung': '`%x` gibt hexadezimal ohne Präfix aus. Mit `%#x` käme `0xff`, mit `%o` käme `377`.'},
    {'id': 'p15', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Wie gibst du ein Prozentzeichen mit `printf` aus?',
     'optionen': ['`%%`', '`\\%`', '`%`', '`%p`'], 'richtig': 0,
     'erklaerung': 'Im Formatstring leitet `%` einen Platzhalter ein. Ein echtes Prozentzeichen schreibt man doppelt.'},
    {'id': 'p16', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Was gibt `printf("[%.2s]", "abc");` aus?',
     'optionen': ['`[ab]`', '`[abc]`', '`[ abc]`', '`[bc]`'], 'richtig': 0,
     'erklaerung': 'Bei Zeichenketten ist die Genauigkeit die höchste Zahl ausgegebener Zeichen.'},
]
