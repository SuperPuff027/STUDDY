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
        {'titel': 'Pipelining', 'punkte': [14, 16, 12, 14, 12], 'block': '2027-01-07-2', 'typen': [
            {'text': 'Datenkonflikte angeben, Stall oder Forwarding entscheiden', 'in': [1, 2, 3, 4, 5], 'pkt': '4'},
            {'text': 'Inhalt der Pipeline-Register eintragen (mit Forwarding)', 'in': [1, 2, 3, 4, 5], 'pkt': '8'},
            {'text': 'Strukturkonflikt erklären oder auflösen', 'in': [2, 4], 'pkt': '2'},
            {'text': 'Steuerungskonflikt erkennen', 'in': [1], 'pkt': '2'},
        ]},
        {'titel': 'Universalrechner', 'punkte': [9, 9, 9, 9, 9], 'block': '2027-01-02-1', 'typen': [
            {'text': 'Speicherinhalt (Steuerwörter) binär für eine Formel eintragen, z. B. $3a - b$', 'in': [1, 2, 3, 4, 5], 'pkt': '9'},
        ]},
        {'titel': 'Cachespeicher', 'punkte': [8, 9, 11, 7, 9], 'block': '2027-01-08-2', 'typen': [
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
        {'titel': 'Komponenten von Computersystemen', 'punkte': [5, 5, 5, 6, 6], 'block': '2027-01-08-2', 'typen': [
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


ST_K = ['18/19', '18/19 W', '19/20', '19/20 W', '20/21', '20/21 W', '21/22', '21/22 W', '22/23', '22/23 W', '23/24', '23/24 W', '24/25', '24/25 W', '25/26', '25/26 W']

ST = {
    'fach': 'schaltungstheorie',
    'quelle': '16 Altklausuren WS 18/19 bis WS 25/26, jeweils Klausur und Wiederholung (W)',
    'klausuren': ST_K,
    'fenster': {'ab': 9, 'text': 'seit 22/23'},
    'hinweis': 'Aufgabentypen zähle ich in der ganzen Klausur, auch wenn sie nur als Kurzfrage vorkommen. Die Punkte pro Aufgabe zählen nur die Hauptaufgaben. Kurzfragen gibt es seit WS 21/22. Seit WS 24/25 hat die Klausur 75 statt 90 Punkte. WS 19/20 W hatte zusätzlich 1 Punkt „Verhaltenskodex“, der hier fehlt. Die Zuordnung „Zweitor mit nichtlinearem Element“ (21/22) und „Nicht-lineares Zweitor“ (24/25) zu Zweitore ist meine Entscheidung; beide enthalten auch Linearisierung.',
    'aufgaben': [
        {'titel': 'Analyseverfahren: Netzwerkgraph, KCL/KVL, Tableau, reduzierte KSA', 'punkte': [25, 31, 18, 12, 37, 22, 19, 20, 18, 15, 18, 20, 15, 15, 15, 12], 'block': ['2027-01-02-2', '2027-01-04-1', '2027-01-07-1'], 'typen': [
            {'text': 'Knoteninzidenzmatrix $A$ oder Maschenmatrix $B$ aufstellen (KCL, KVL in Nullraum- oder Bildraumdarstellung)', 'in': [1, 2, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]},
            {'text': 'Schaltung für die reduzierte Knotenspannungsanalyse vorbereiten und Gleichungssystem aufstellen', 'in': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]},
            {'text': 'Netzwerkgraph zeichnen, Knoten $n$ und Zweige $b$ zählen oder Schaltung aus dem Graphen zeichnen', 'in': [1, 2, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16]},
            {'text': 'Nullor, Nullator oder Norator berücksichtigen (meist in der KSA)', 'in': [2, 4, 7, 8, 9, 10, 11, 12, 13, 15]},
            {'text': 'Baumkonzept: Baum wählen, KCL/KVL zum Baum, Zusammenhang von $A$ und $B$', 'in': [1, 5, 7, 10, 11, 12, 15, 16]},
            {'text': 'Superpositionsprinzip anwenden oder begründen', 'in': [1, 3, 5, 11]},
            {'text': 'Prüfen, ob ein Strom- oder Spannungsvektor ein Betriebspunkt ist', 'in': [8, 11]},
        ]},
        {'titel': 'Zweitore und Mehrtore', 'punkte': [16, 18, 22, 21, 29, 42, 24, 19, 22, 14, 14, 11, 14, 12, 13, 11], 'block': '2026-12-27-1', 'typen': [
            {'text': 'Zweitorbeschreibung aufstellen ($R$, $G$, $H$, $H\'$ oder $A$)', 'in': list(range(1, 17))},
            {'text': 'Eigenschaft begründen: verlustlos, quellenfrei, passiv oder aktiv', 'in': [1, 2, 3, 7, 9, 10, 11, 12, 13, 14, 15, 16]},
            {'text': 'Reziprozität prüfen oder Bedingung dafür angeben', 'in': [1, 5, 7, 8, 9, 11, 12, 14, 15, 16]},
            {'text': 'Spezielles Zwei- oder Mehrtor oder Eintorverhalten erkennen (Gyrator, Zirkulator, Übertrager, Nullor …)', 'in': [6, 8, 10, 11, 13, 14, 15]},
            {'text': 'Parametrische Beschreibung oder Messungen dafür', 'in': [2, 3, 8, 11, 12, 15]},
            {'text': 'Zusammenschaltung: Art der Verschaltung, Gesamtmatrix', 'in': [8, 11, 13]},
            {'text': 'Umkehrbarkeit prüfen', 'in': [8, 11, 14]},
        ]},
        {'titel': 'Komplexe Wechselstromrechnung', 'punkte': [12, 12, 14, 19, 13, 12, 12, 12, 12, 14, 14, 17, 11, 0, 10, 12], 'block': '2027-01-19-1', 'typen': [
            {'text': 'Zeiger aufstellen und über die Bauteile umrechnen', 'in': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16]},
            {'text': 'Steady-State-Antwort im Zeitbereich angeben', 'in': [1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16]},
            {'text': 'Komplexe Leistung, Wirk- und Blindleistung', 'in': [2, 4, 5, 7, 8, 10, 11, 12, 15]},
            {'text': 'Zwei Quellen mit verschiedenen Kreisfrequenzen überlagern', 'in': [3, 9, 11, 16]},
        ]},
        {'titel': 'Reaktanzen: nichtlineare $L$ und $C$, Memristor, reaktive Zweitore', 'punkte': [11, 0, 13, 0, 0, 14, 0, 11, 16, 16, 11, 0, 0, 15, 0, 15], 'block': '2027-01-18-1', 'typen': [
            {'text': 'Arbeit oder Energie berechnen', 'in': [1, 3, 6, 7, 8, 9, 10, 11, 12, 13]},
            {'text': 'Eigenschaft bestimmen: kapazitiv, induktiv, memristiv, ladungs- oder flussgesteuert', 'in': [3, 6, 7, 8, 11, 12, 14, 16]},
            {'text': 'Zeitverlauf von Ladung, Fluss, Strom oder Spannung bestimmen', 'in': [3, 6, 8, 9, 10, 11]},
            {'text': 'Reaktives Zweitor beschreiben (Fluss oder Ladung statt Strom und Spannung)', 'in': [14, 16]},
        ]},
        {'titel': 'Arbeitspunkt, Linearisierung, Newton-Raphson', 'punkte': [26, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 16, 0, 14, 15, 15], 'block': '2026-12-28-2', 'typen': [
            {'text': 'Nichtlineares Element im Arbeitspunkt linearisieren', 'in': list(range(1, 17))},
            {'text': 'Arbeitspunkt bestimmen, graphisch oder rechnerisch', 'in': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16]},
            {'text': 'Kleinsignal-Ersatzschaltbild zeichnen', 'in': [4, 7, 8, 9, 13, 14, 16]},
            {'text': 'Newton-Raphson: Jacobimatrix, ein Iterationsschritt', 'in': [1, 4, 11, 12]},
        ]},
        {'titel': 'Eintore, Zweipolersatzschaltung, Kennlinien', 'punkte': [0, 29, 23, 0, 0, 0, 18, 8, 0, 0, 0, 0, 27, 11, 0, 0], 'block': '2027-01-08-1', 'typen': [
            {'text': 'Dualwandlung: duales Eintor oder Netzwerk zeichnen', 'in': [1, 2, 3, 5, 7, 8, 9, 10, 12, 13, 14, 16]},
            {'text': 'Zweipolersatzschaltung: Leerlaufspannung, Kurzschlussstrom, Innenwiderstand, Thévenin oder Norton', 'in': [1, 2, 3, 5, 7, 8, 9, 11, 12, 14, 16]},
            {'text': 'Kennlinie graphisch: Kennlinienaddition, Diodenkennlinie, Quellkennlinie eintragen', 'in': [1, 2, 3, 7, 8, 11, 13, 14, 15, 16]},
        ]},
        {'titel': 'Operationsverstärker', 'punkte': [0, 0, 0, 27, 11, 0, 8, 12, 8, 13, 0, 11, 0, 0, 13, 0], 'block': '2026-12-30-1', 'typen': [
            {'text': 'Operationsverstärker kommt vor (Hauptaufgabe oder Kurzfrage)', 'in': [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15]},
            {'text': 'Bereich bestimmen: linear, positive oder negative Sättigung, Geltungsbereich der Eingangsspannung', 'in': [4, 5, 7, 8, 10, 11, 12, 14, 15]},
            {'text': 'Ersatzschaltbild für die Sättigung oder Übertragungskennlinie zeichnen', 'in': [5, 7, 8, 12, 15]},
        ]},
        {'gemischt': True, 'titel': 'Kurzfragen', 'punkte': [0, 0, 0, 0, 0, 0, 9, 8, 14, 18, 17, 15, 8, 8, 9, 10], 'block': None, 'typen': [
            {'text': 'Eigene Aufgabe mit Ankreuz- und Kurzrechenfragen, Themen gemischt', 'in': [7, 8, 9, 10, 11, 12, 13, 14, 15, 16]},
        ]},
    ],
}

DT = {
    'fach': 'digitaltechnik',
    'quelle': 'die 10 Klausuren der letzten 5 Jahre, WS 21/22 bis WS 25/26 (je Klausur und Wiederholung W), alle 60 Punkte',
    'klausuren': ['21/22', '21/22 W', '22/23', '22/23 W', '23/24', '23/24 W', '24/25', '24/25 W', '25/26', '25/26 W'],
    'hinweis': 'Aufgabentypen zähle ich in der ganzen Klausur. Gemischte Aufgaben habe ich nach ihrem Schwerpunkt einsortiert: „Schaltungsentwurf“ mit CMOS-Teil steht bei Kombinatorik, „Realisierung“ (MOSFET und Inverter) bei MOSFET. „Basics“ 22/23 W und „Allgemeine Fragen“ 25/26 sind Ankreuzfragen.',
    'aufgaben': [
        {'titel': 'Logikminimierung: Karnaugh, Quine, McCluskey', 'punkte': [13, 23, 11, 9, 15, 16, 16, 16, 12, 11], 'block': '2027-01-04-2', 'typen': [
            {'text': 'Karnaugh-Diagramm zu DMF oder KMF', 'in': list(range(1, 11))},
            {'text': 'Quine-Tabelle: Primimplikanten oder Primimplikate bestimmen', 'in': [1, 2, 3, 4, 5, 7, 8, 9]},
            {'text': 'McCluskey-Überdeckungstabelle: Kerne, Dominanzen, Kosten', 'in': [1, 2, 3, 5, 6, 8, 9, 10]},
            {'text': 'Kernprimimplikant gegen Primimplikant erklären oder bestimmen', 'in': [1, 4, 5, 6, 7, 8, 9]},
            {'text': 'Don’t-Cares bei der Minimierung', 'in': [8]},
        ]},
        {'titel': 'Boolesche Algebra', 'punkte': [8, 12, 7, 12, 13, 14, 10, 11, 9, 8], 'block': '2027-01-04-2', 'typen': [
            {'text': 'Normalform aufstellen oder benennen (DNF, KNF, KDNF, KKNF, Min- oder Maxterme)', 'in': list(range(1, 11))},
            {'text': 'Gatterschaltbild zu einer Funktion zeichnen', 'in': [4, 5, 6, 7, 8, 9, 10]},
            {'text': 'Kofaktoren bilden oder Shannon-Aussage prüfen', 'in': [1, 2, 4, 5, 9, 10]},
            {'text': 'Aussage zeigen oder widerlegen: gilt nicht allgemein, tautologisch, kontradiktorisch, abhängig von einer Variablen', 'in': [4, 5, 6, 9, 10]},
            {'text': 'Algebraisch vereinfachen', 'in': [1, 3, 4, 9]},
            {'text': 'Venn-Diagramm', 'in': [1, 3, 8, 10]},
            {'text': 'Literallänge angeben', 'in': [5, 7, 9]},
        ]},
        {'titel': 'Sequentielle Schaltungen: Timing und Pipelining', 'punkte': [5, 11, 13, 9, 8, 7, 10, 10, 12, 13], 'block': '2027-01-19-2', 'typen': [
            {'text': 'Längsten Pfad markieren und maximale Taktfrequenz berechnen', 'in': list(range(1, 11))},
            {'text': 'Latenz und Durchsatz angeben', 'in': list(range(1, 11))},
            {'text': 'Hold-Bedingung prüfen (kürzester Pfad)', 'in': [1, 3, 4, 5, 6, 7, 8, 9, 10]},
            {'text': 'Pipelineregister einfügen oder Platzierung bewerten', 'in': [1, 2, 3, 6, 7, 8, 9, 10]},
            {'text': 'Registertyp R1 oder R2 für die Pipelinestufe wählen', 'in': [7, 10]},
        ]},
        {'titel': 'CMOS-Logik', 'punkte': [15, 9, 0, 19, 0, 0, 9, 9, 8, 11], 'block': '2027-01-06-2', 'typen': [
            {'text': 'Transistorschaltung zu einer Funktion zeichnen oder Pull-Up-/Pull-Down-Netz ergänzen', 'in': list(range(1, 11))},
            {'text': 'Verzögerungszeiten oder Zeitdiagramm mit Flanken', 'in': [1, 2, 4, 5, 6, 9, 10]},
            {'text': 'Logikfunktion aus der Transistorschaltung ablesen', 'in': [1, 4, 6, 7, 10]},
            {'text': 'Transistorweiten für symmetrisches Schalten dimensionieren', 'in': [1, 2, 4, 6, 9]},
            {'text': 'Verlustleistung: kapazitiv oder Kurzschluss', 'in': [1, 2, 4, 5, 10]},
            {'text': 'Funktion umformen, damit weniger Transistoren nötig sind', 'in': [3, 8, 10]},
        ]},
        {'titel': 'Kombinatorischer Schaltungsentwurf', 'punkte': [15, 0, 20, 0, 8, 9, 0, 0, 8, 10], 'block': '2027-01-18-2', 'typen': [
            {'text': 'Multiplexer auf Gatterebene oder Funktion mit Multiplexern realisieren', 'in': [2, 4, 5, 10]},
            {'text': 'Wahrheitstabelle für eine beschriebene Schaltung aufstellen (Zähler, Komparator, Parity)', 'in': [1, 2, 3]},
            {'text': 'Addierer: Propagate und Generate, Verzögerung bis zum Ergebnis', 'in': [1, 3, 9]},
        ]},
        {'titel': 'MOSFET', 'punkte': [4, 5, 9, 0, 10, 8, 5, 8, 7, 7], 'block': '2027-01-06-2', 'typen': [
            {'text': 'Aufbau: Anschlüsse, Dotierung, Typ, Ladungsträger', 'in': [1, 2, 3, 5, 6, 7, 8, 9, 10]},
            {'text': 'Arbeitsbereich bestimmen und begründen', 'in': [2, 3, 4, 6, 7, 8, 9]},
            {'text': 'Kanal einzeichnen', 'in': [5, 7, 8, 9]},
            {'text': 'Kennlinie zeichnen oder zuordnen', 'in': [1, 2, 5, 10]},
        ]},
        {'titel': 'Zustandsautomaten (FSM)', 'punkte': [0, 0, 0, 0, 6, 6, 10, 6, 0, 0], 'block': '2027-01-20-2', 'typen': [
            {'text': 'Moore oder Mealy bestimmen oder umwandeln', 'in': [5, 6, 7, 8]},
            {'text': 'Zustandsübergangsdiagramm zeichnen', 'in': [5, 6, 7]},
            {'text': 'Zeitdiagramm einer FSM vervollständigen', 'in': [6, 8]},
        ]},
        {'gemischt': True, 'titel': 'Ankreuzfragen gemischt', 'punkte': [0, 0, 0, 11, 0, 0, 0, 0, 4, 0], 'block': None, 'typen': [
            {'text': 'Eigene Aufgabe mit Ankreuzfragen', 'in': [4, 9]},
        ]},
    ],
    'langzeit': {
        'text': 'Alle 34 Klausuren WS 08/09 bis WS 25/26. Gezählt ist, ob das Stichwort in der Klausur vorkommt. Das ist gröber als oben.',
        'n': 34, 'neu': 25,
        'themen': [
            {'text': 'Timing: Setup, Hold, Taktfrequenz', 'in': list(range(1, 35))},
            {'text': 'Karnaugh-Diagramm', 'in': [1, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]},
            {'text': 'CMOS-Transistorschaltung', 'in': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]},
            {'text': 'Normalformen, Min- und Maxterme, Kofaktoren', 'in': [2, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]},
            {'text': 'MOSFET', 'in': [1, 2, 3, 4, 5, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]},
            {'text': 'Zustandsautomat (FSM)', 'in': [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 29, 30, 31, 32]},
            {'text': 'Quine oder McCluskey (erst ab WS 13/14)', 'in': [11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]},
            {'text': 'Pipelining', 'in': [2, 3, 4, 5, 7, 8, 9, 20, 21, 22, 25, 26, 27, 30, 31, 33, 34]},
            {'text': 'Zahlendarstellung', 'in': [2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 21, 33]},
            {'text': 'Addierer (Ripple-Carry, Halb-, Volladdierer)', 'in': [7, 11, 12, 20, 23, 24, 25, 27, 28, 29, 30, 33]},
            {'text': 'Multiplexer', 'in': [8, 12, 14, 20, 21, 22, 26, 28, 29, 30, 34]},
            {'text': 'Speicher (SRAM, DRAM)', 'in': [1, 2, 3, 4, 5, 6, 10]},
            {'text': 'Flip-Flop oder Latch', 'in': [1, 2, 3, 12, 23]},
        ],
    },
}

# Fächer, für die mir keine Klausuren zur Auswertung vorliegen
FEHLT = [
    {'fach': 'analysis', 'text': 'Das Altklausurenheft liegt mir nicht vor.', 'brauche': 'das Heft GOP 1 (LA.pdf)'},
    {'fach': 'linalg', 'text': 'Das Altklausurenheft liegt mir nicht vor. Laut Fachschaft sind die alten Klausuren wegen des Lehrstuhlwechsels nur ein grober Anhaltspunkt.', 'brauche': 'das Heft GOP 1 (LA.pdf)'},
    {'fach': 'programmieren', 'text': 'Es gibt keine Probe- oder Altklausur. Laut Skript (Kap. 1.5, S. 17–19) ist der Teil Programmieren eine Moodle-Prüfung am Rechner, etwa 45 Minuten, ohne Hilfsmittel. Der Code wird mit Testdaten geprüft, und du darfst ohne Punktabzug korrigieren, bis er läuft. Die Aufgabentypen werden vor der Prüfung bekannt gegeben. Wichtig sind vor allem die Programmieraufgaben vom Ende des Semesters.', 'brauche': 'die angekündigten Aufgabentypen, sobald sie in Moodle stehen'},
]
