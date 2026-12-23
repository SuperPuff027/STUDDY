# Häufigkeiten und Prognose. Nur aus Klausuren, die tatsächlich ausgewertet wurden.
# Wahrscheinlichkeit: Regel von Laplace (k + 1) / (n + 2) bei k Treffern in n Klausuren.
# Sie ist eine Schätzung aus wenigen Klausuren, keine Garantie.

METHODE = '''Gezählt habe ich, in wie vielen der ausgewerteten Klausuren ein Aufgabentyp vorkommt. Daraus schätze ich die Wahrscheinlichkeit für die nächste Klausur mit der Regel von Laplace:

$$p = \\frac{k + 1}{n + 2}$$

$k$ ist die Zahl der Klausuren mit diesem Aufgabentyp, $n$ die Zahl aller ausgewerteten Klausuren. Bei $n = 5$ heißt das: 5 von 5 ergibt 86 %, 4 von 5 ergibt 71 %, 3 von 5 ergibt 57 %, 2 von 5 ergibt 43 %, 1 von 5 ergibt 29 %.

Die Formel kommt nie auf 100 %, weil fünf Klausuren nicht beweisen, dass ein Typ immer kommt. Sie sagt nichts darüber, ob der Lehrstuhl das Format ändert.'''

CT = {
    'fach': 'computertechnik',
    'quelle': 'Probeklausuren 1 bis 5 aus Moodle (Angaben mit Lösungen)',
    'klausuren': ['PK 1', 'PK 2', 'PK 3', 'PK 4', 'PK 5'],
    'hinweis': 'Der Ordner heißt „ihre Klausur wird in Moodle sein“. Die echte Klausur läuft also in Moodle. Aufgaben, bei denen man in eine Abbildung zeichnet, könnten dort anders gestellt werden, etwa als Auswahl oder Eingabefeld. Was genau sich ändert, weiß ich nicht.',
    'aufgaben': [
        {'titel': 'Arithmetische Schaltungen: Datenpfad und Steuerung', 'punkte': [29, 30, 32, 25, 25], 'block': '2026-12-27-2', 'typen': [
            {'text': 'Moore-Automat erweitern, der einen gegebenen Datenpfad steuert', 'in': [1, 2, 3, 4, 5], 'pkt': '6–9'},
            {'text': 'ROM-Inhalte binär eintragen (Zustandskodierung 001, 010, …)', 'in': [1, 2, 3, 4, 5], 'pkt': '5'},
            {'text': 'Teilschaltungen A, B (C) des Datenpfads entwerfen', 'in': [1, 2, 3, 4, 5], 'pkt': '2–6 je Teil'},
            {'text': 'Teilschaltung mit ASCII-Werten (Ziffer erkennen, Klein- in Großbuchstaben)', 'in': [2, 3, 4, 5]},
            {'text': 'Carry-Look-Ahead: Formeln für Überträge, Generate/Propagate oder Gruppensignale', 'in': [1, 2, 4], 'pkt': '2–3'},
            {'text': 'Gatterschaltung mit Fan-In-Grenze, Gatterlaufzeiten τ zählen', 'in': [1, 2, 3], 'pkt': '2–4'},
            {'text': 'Multiplexer oder Demultiplexer aus Gattern', 'in': [1, 2], 'pkt': '2–3'},
            {'text': 'Überlauf-Erkennung im Zweierkomplement als Schaltung', 'in': [3]},
        ]},
        {'titel': 'MMIX', 'punkte': [23, 32, 32, 28, 34], 'block': '2027-01-02-1', 'typen': [
            {'text': 'Assembler- und Loaderbefehle: LOC, Datenworte anlegen, Namensraum (PREFIX), IS', 'in': [1, 2, 3, 4, 5], 'pkt': '5–8'},
            {'text': 'Befehl in ein 32-Bit-Befehlswort übersetzen (ADD, LDT, JMP, BZ, SLU, LDO, BN, SUB)', 'in': [1, 2, 3, 4, 5], 'pkt': '2–6'},
            {'text': 'Lade- und Speicherbefehle mit Alignment: Speicher- oder Registerinhalt hexadezimal', 'in': [1, 2, 3, 4, 5], 'pkt': '4–9'},
            {'text': 'Arithmetische Befehle: Formel in MMIX-Code', 'in': [1, 2, 3, 4, 5], 'pkt': '3–7'},
            {'text': 'Funktionsaufruf und Stack: Register sichern, Parameter übergeben', 'in': [1, 2, 3, 4, 5], 'pkt': '4–7'},
            {'text': 'Spezialregister rA und Bitoperationen (Bit setzen, löschen, ändern)', 'in': [3, 4, 5], 'pkt': '4–5'},
        ]},
        {'titel': 'Pipelining', 'punkte': [14, 16, 12, 14, 12], 'block': None, 'typen': [
            {'text': 'Datenkonflikte angeben, Stall oder Forwarding entscheiden', 'in': [1, 2, 3, 4, 5], 'pkt': '4'},
            {'text': 'Inhalt der Pipeline-Register eintragen (mit Forwarding)', 'in': [1, 2, 3, 4, 5], 'pkt': '8'},
            {'text': 'Strukturkonflikt erklären oder auflösen', 'in': [2, 4], 'pkt': '2'},
            {'text': 'Steuerungskonflikt erkennen', 'in': [1], 'pkt': '2'},
        ]},
        {'titel': 'Universalrechner', 'punkte': [9, 9, 9, 9, 9], 'block': '2027-01-02-1', 'typen': [
            {'text': 'Speicherinhalt (Steuerwörter) binär für eine Formel eintragen, z. B. $3a - b$', 'in': [1, 2, 3, 4, 5], 'pkt': '9'},
        ]},
        {'titel': 'Cachespeicher', 'punkte': [8, 9, 11, 7, 9], 'block': None, 'typen': [
            {'text': 'Cachegröße, Schlüssel- oder Tag-Bits aus Adressbreite berechnen', 'in': [1, 2, 3, 4, 5], 'pkt': '2–3'},
            {'text': 'Adresse zerlegen: welcher Rahmen bzw. welche Rahmengröße (direkt abgebildet)', 'in': [1, 3, 4, 5], 'pkt': '2'},
            {'text': 'Mittlere Zugriffszeit oder Hit-Rate berechnen', 'in': [2, 3, 5], 'pkt': '2'},
            {'text': 'Theorie: Zuordnung der Cache-Arten, Tag-Bits, set- gegen voll-assoziativ', 'in': [1, 2, 4], 'pkt': '2–3'},
        ]},
        {'titel': 'Darstellung von Zahlen und Zeichen', 'punkte': [7, 6, 6, 5, 5], 'block': '2026-12-27-2', 'typen': [
            {'text': 'IEEE 754 kodieren oder dekodieren (32 oder 64 Bit)', 'in': [1, 2, 3, 5], 'pkt': '3'},
            {'text': 'Zweierkomplement: Binärdarstellung eintragen oder Frage dazu (warum +1, Überlauf)', 'in': [1, 2, 4, 5], 'pkt': '2'},
            {'text': 'Darstellbare Festkommawerte für gegebene $b$, $r$, $n$ eintragen', 'in': [3, 4], 'pkt': '3'},
            {'text': 'Gleitkomma-Theorie: Schritte der Addition, Abstand benachbarter Zahlen', 'in': [1, 2], 'pkt': '1–2'},
        ]},
        {'titel': 'Komponenten von Computersystemen', 'punkte': [5, 5, 5, 6, 6], 'block': None, 'typen': [
            {'text': 'Festplatte: Sektor, Sektorgröße, Verwaltungsinformationen', 'in': [1, 3, 4, 5], 'pkt': '1–3'},
            {'text': 'Harvard- gegen von-Neumann-Architektur', 'in': [1, 3, 4], 'pkt': '2'},
            {'text': 'Wo im Prozessor: Befehlsregister, Direktoperanden', 'in': [4, 5], 'pkt': '2'},
            {'text': 'Netzteil: Blockschaltbild oder Spannungen', 'in': [2, 5], 'pkt': '2–4'},
            {'text': 'Optischer Datenträger (Pit und Land)', 'in': [2], 'pkt': '1'},
            {'text': 'Grafikkarte: Front- und Back-Buffer', 'in': [3], 'pkt': '2'},
        ]},
        {'titel': 'Befehlssätze und deren Klassifikation', 'punkte': [4, 0, 3, 0, 0], 'block': '2027-01-02-1', 'typen': [
            {'text': 'Load/Store, Register-Register, Ein-/Zwei-/Dreiadressmaschine, CISC gegen RISC', 'in': [1, 3], 'pkt': '3–4'},
        ]},
    ],
}

# Fächer, für die mir keine Klausuren zur Auswertung vorliegen
FEHLT = [
    {'fach': 'schaltungstheorie', 'text': 'Die 16 Altklausuren mit Lösungen liegen mir nicht vor. Bekannt ist nur aus deinem Plan: Analyseverfahren kam in allen 16 vor.', 'brauche': 'die 16 Altklausuren (PDF)'},
    {'fach': 'digitaltechnik', 'text': 'Die 34 Altklausuren (WS 08/09 bis WS 25/26) liegen mir nicht vor. Zentral- und Tutorübungen habe ich, die zählen aber nicht als Klausuren.', 'brauche': 'die 34 Altklausuren (PDF)'},
    {'fach': 'analysis', 'text': 'Das Altklausurenheft liegt mir nicht vor.', 'brauche': 'das Heft GOP 1 (LA.pdf)'},
    {'fach': 'linalg', 'text': 'Das Altklausurenheft liegt mir nicht vor. Laut Fachschaft sind die alten Klausuren wegen des Lehrstuhlwechsels nur ein grober Anhaltspunkt.', 'brauche': 'das Heft GOP 1 (LA.pdf)'},
    {'fach': 'programmieren', 'text': 'Es gibt keine Probe- oder Altklausur.', 'brauche': None},
]
