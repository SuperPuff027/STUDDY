#!/usr/bin/env python3
"""Erzeugt data/plan.json und data/bloecke/<id>.json.

Die App liest nur die JSON-Dateien. Dieses Skript ist eine Schreibhilfe:
Plan und Kopfdaten der Blöcke stehen hier, Folien, Kurz-Zusammenfassungen und
Fragen in tools/inhalte/<id>.py (Variablen FOLIEN, FRAGEN, THEMEN_EXTRA).
Ein Block geht auch ohne dieses Skript: einfach eine JSON-Datei nach dem
gleichen Schema in data/bloecke/ legen und in plan.json eintragen.

Aufruf:  python3 tools/build_data.py
"""
import importlib.util, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data')

FAECHER = {
    'schaltungstheorie': {'name': 'Schaltungstheorie', 'kurz': 'Schaltung', 'farbe': '#FFB31A'},
    'analysis': {'name': 'Analysis 1', 'kurz': 'Analysis', 'farbe': '#FF6F61'},
    'linalg': {'name': 'Lineare Algebra', 'kurz': 'LinAlg', 'farbe': '#8F7BFF'},
    'digitaltechnik': {'name': 'Digitaltechnik', 'kurz': 'Digital', 'farbe': '#2CC98A'},
    'computertechnik': {'name': 'Computertechnik', 'kurz': 'CT', 'farbe': '#38A8F5'},
    'programmieren': {'name': 'Programmieren', 'kurz': 'Programmieren', 'farbe': '#FF85C2'},
}

# Lange Zusammenfassungen (Seitenbilder aus dem Karteikarten-Repo, Ordner zf/)
ZF = [
    ('st', 'schaltungstheorie', 'Schaltungstheorie: Zusammenfassung', 'zf/schaltungstheorie/', 58),
    ('an12', 'analysis', 'Analysis 1: Zusammenfassung Kapitel 1–2', 'zf/analysis1/zusammenfassung/', 18),
    ('an34', 'analysis', 'Analysis 1: Zusammenfassung Kapitel 3–4', 'zf/analysis1/kapitel3-4/', 8),
    ('an5', 'analysis', 'Analysis 1: Zusammenfassung Kapitel 5', 'zf/analysis1/kapitel5/', 8),
    ('anrez', 'analysis', 'Analysis 1 in Rezepten', 'zf/analysis1/rezepte/', 24),
    ('la', 'linalg', 'Lineare Algebra: Zusammenfassung Kapitel 1–18', 'zf/linalg/zusammenfassung/', 11),
    ('larez', 'linalg', 'Lineare Algebra in Rezepten', 'zf/linalg/rezepte/', 20),
    ('ct', 'computertechnik', 'Computertechnik: Zusammenfassung Kapitel 1–8', 'zf/computertechnik/zusammenfassung/', 17),
    ('pr24', 'programmieren', 'Programmieren: Zusammenfassung Kapitel 2–4', 'zf/programmieren/zusammenfassung/', 13),
    ('pr5', 'programmieren', 'Programmieren: Zusammenfassung Kapitel 5', 'zf/programmieren/kapitel5/', 8),
    ('prsyn', 'programmieren', 'C-Syntax-Überblick', 'zf/programmieren/c-syntax/', 14),
    ('praufg', 'programmieren', 'Programmieraufgaben 04 und 05', 'zf/programmieren/aufgaben/', 19),
]

def zl(doc, seite, text):
    return {'doc': doc, 'seite': seite, 'text': text}

def th(id, titel, skript=None, lernziel=None, zf=None):
    d = {'id': id, 'titel': titel}
    if skript: d['skript'] = skript
    if lernziel: d['lernziel'] = lernziel
    if zf: d['zfLinks'] = zf
    return d

def au(id, art, text, stufe='kern', pdf=None, loesung=None, themen=None, quelle=None, details=None, erledigt=None):
    d = {'id': id, 'art': art, 'stufe': stufe, 'text': text}
    if pdf is not None: d['pdfSeite'] = pdf
    if loesung is not None: d['loesung'] = loesung
    if themen: d['themen'] = themen
    if quelle: d['quelle'] = quelle
    if details: d['details'] = details
    if erledigt: d['erledigt'] = True
    return d

B = []  # alle Blöcke

PRH_A = 'Code im Repo-Ordner mit `clang -o p p.c` übersetzen. Die erwartete Ausgabe steht im Skript direkt unter der Aufgabe, eine Musterlösung nicht.'
UC_HINWEIS = 'Ohne Board zu Hause: den Code auf Papier schreiben und jeden Registerzugriff Bit für Bit begründen. Laufen lassen geht nur im Eikon-Tutorium. Seiten sind die im Skript „Mikrocontroller-Programmierung“, PDF-Seite gleich gedruckter Seite.'

def block(datum, nr, fach, titel, beschreibung, themen, aufgaben, zfLinks=None, karten=None, ablauf=None):
    b = {'id': f'{datum}-{nr}', 'datum': datum, 'block': nr, 'fach': fach, 'titel': titel,
         'beschreibung': beschreibung, 'dauerMin': 120, 'abfrageVon': None,
         'themen': themen, 'aufgaben': aufgaben}
    if zfLinks: b['zfLinks'] = zfLinks
    if karten: b['karten'] = karten
    if ablauf: b['ablauf'] = ablauf
    B.append(b)
    return b

ABLAUF = '5 min Abfrage, 10 min Slideshow, 90 min Themen und Aufgaben, 15 min Abschlussabfrage.'

# ---------------------------------------------------------------- 23.12.
block('2026-12-23', 1, 'schaltungstheorie', 'Altklausur Schaltungstheorie WS 18/19',
      'Die erste Altklausur: gerechnet bis Aufgabe 2 e, der Rest ist noch offen.', [], [
          au('a1', 'altklausur', 'WS 18/19, Aufgabe 1', erledigt=True),
          au('a2', 'altklausur', 'WS 18/19, Aufgabe 2 a bis e', erledigt=True),
          au('a3', 'altklausur', 'WS 18/19, Aufgabe 2 f bis j (Tableaugleichungen, Rest)'),
          au('a4', 'altklausur', 'WS 18/19, Aufgabe 3: Newton-Raphson-Verfahren (26 Punkte)'),
          au('a5', 'altklausur', 'WS 18/19, Aufgabe 4: Nichtlineare Induktivität (11 Punkte)'),
          au('a6', 'altklausur', 'WS 18/19, Aufgabe 5: Komplexe Wechselstromrechnung (12 Punkte)'),
      ])

block('2026-12-25', 1, 'schaltungstheorie', 'Altklausur Schaltungstheorie WS 19/20',
      'Die Teile, die mit dem Stoff bis Kapitel 7.9 gehen. Wechselstromrechnung und Reaktanzen kommen später.', [], [
          au('a1', 'altklausur', 'WS 19/20, Aufgabe 3: Zweitore (22 Punkte)', pdf='6–8', loesung=True),
          au('a2', 'altklausur', 'WS 19/20, Aufgabe 4: Eintorschaltung (23 Punkte)', pdf='9–12', loesung=True,
             details='In d nur das Ersatzschaltbild zeichnen. Den Namen der Ersatzschaltung lernst du erst in Kapitel 8.3.2.'),
          au('a3', 'altklausur', 'WS 19/20, Aufgabe 1 a und d bis g (9 Punkte)', pdf='2–3', loesung=True,
             details='d und f gehen ohne b und c, weil die Gleichung dazu in der Angabe steht.'),
          au('a4', 'altklausur', 'WS 19/20, Aufgabe 1 b und c (9 Punkte)', 'bonus', pdf=2, loesung=True,
             details='Braucht die Quellenumwandlung und die Umwandlung der stromgesteuerten Quelle aus Kapitel 7.10. Sonst am 11.1.'),
      ])

# ---------------------------------------------------------------- Schaltungstheorie
block('2026-12-28', 1, 'schaltungstheorie', 'Zweitore und Mehrtore',
      'Du beschreibst Schaltungen mit zwei oder mehr Toren durch Matrizen und liest daraus ihre Eigenschaften ab.', [
          th('t1', 'Beschreibungsformen und Messvorschrift', 'S. 53–64', 'Zu jeder Beschreibungsform sagen, welche Größen sie aus welchen berechnet, und ein Matrixelement per Messvorschrift bestimmen.'),
          th('t2', 'Eigenschaften: verlustlos, reziprok, umkehrbar', 'S. 69–77', 'Reziprozität, Symmetrie und Verlustlosigkeit an der Matrix ablesen.'),
          th('t3', 'Spezielle Zweitore: gesteuerte Quellen, Nullor, Übertrager, Gyrator, NIK', 'S. 77–85', 'Matrix und Wirkung jedes Spezialzweitors kennen, vor allem was es aus einem Lastwiderstand macht.'),
          th('t4', 'Zusammenschaltung', 'S. 85–92', 'Für Parallel-, Serien- und Kettenschaltung die passende Matrix wählen und verknüpfen.'),
          th('t5', 'Mehrtore', 'S. 117–126', 'Beschreibungen von Zweitoren auf n Tore übertragen.'),
      ], [
          au('a1', 'altklausur', 'WS 23/24, Aufgabe 3', pdf=8, loesung=True, themen=['t1', 't2', 't4']),
          au('a2', 'altklausur', 'WS 25/26 W, Aufgabe 3', pdf=7, loesung=True, themen=['t1', 't3']),
          au('a3', 'altklausur', 'Kurzfragen WS 21/22, Aufgabe 6 a und b', 'bonus', pdf=17, loesung=True),
      ], zfLinks=[zl('st', 17, 'Lange Zusammenfassung S. 17–27'), zl('st', 34, 'Lange Zusammenfassung S. 34–37')],
      karten='Lernset Schaltungstheorie, Kapitel „4 Resistive Zweitore“ und „6 Resistive Mehrtore“', ablauf=ABLAUF)

block('2027-01-01', 2, 'schaltungstheorie', 'Linearisierung und Kleinsignal',
      'Du findest den Arbeitspunkt einer nichtlinearen Schaltung und ersetzt sie dort durch eine lineare.', [
          th('t1', 'Arbeitspunkt', 'S. 41–43', 'Den Arbeitspunkt grafisch als Schnittpunkt zweier Kennlinien und rechnerisch bestimmen.'),
          th('t2', 'Großsignalanalyse', 'S. 43–46', 'Mit stückweise linearen Kennlinien Bereiche durchprobieren und den gültigen finden.'),
          th('t3', 'Linearisierung von Eintoren', 'S. 46–49', 'Die Tangente im Arbeitspunkt aufstellen und den differentiellen Widerstand berechnen.'),
          th('t4', 'Kleinsignalanalyse', 'S. 49–52', 'Großsignal- und Kleinsignalanteil trennen und das Kleinsignal-Ersatzschaltbild zeichnen.'),
          th('t5', 'Linearisierung von Zweitoren', 'S. 65–68', 'Die Jacobi-Matrix eines nichtlinearen Zweitors im Arbeitspunkt bilden.'),
      ], [
          au('a1', 'altklausur', 'WS 25/26 W, Aufgabe 2', pdf=4, loesung=True, themen=['t1', 't3', 't4']),
          au('a2', 'altklausur', 'WS 24/25 W, Aufgabe 4', pdf=8, loesung=True, themen=['t1', 't2', 't5']),
          au('a3', 'altklausur', 'Kurzfragen WS 21/22 W, Aufgabe 7', 'bonus', pdf=17, loesung=True),
      ], zfLinks=[zl('st', 14, 'Lange Zusammenfassung S. 14–16'), zl('st', 20, 'Lange Zusammenfassung S. 20'), zl('st', 57, 'Rezept S. 57')],
      karten='Lernset Schaltungstheorie, Kapitel „3 Resistive Eintore“ und „4 Resistive Zweitore“', ablauf=ABLAUF)

block('2027-01-03', 1, 'schaltungstheorie', 'Operationsverstärker',
      'Du analysierst OpAmp-Schaltungen im linearen Bereich und in beiden Sättigungen.', [
          th('t1', 'Modell und drei Bereiche', 'S. 94–98'),
          th('t2', 'Nullormodell', 'S. 98–99'),
          th('t3', 'Grundschaltungen', 'S. 99–105'),
          th('t4', 'Stückweise lineare Widerstände', 'S. 105–108'),
          th('t5', 'Lineare OpAmp-Schaltungen', 'S. 108–116'),
      ], [
          au('a1', 'altklausur', 'WS 21/22, Aufgabe 4', pdf=13, loesung=True),
          au('a2', 'altklausur', 'WS 23/24 W, Aufgabe 4', pdf=10, loesung=True),
          au('a3', 'altklausur', 'WS 21/22 W, Aufgabe 3 a bis d', 'bonus', pdf=8, loesung=True),
          au('a4', 'altklausur', 'Kurzfragen WS 22/23, Aufgabe 7 ohne d', 'bonus', pdf=14, loesung=True),
      ], zfLinks=[zl('st', 27, 'Lange Zusammenfassung S. 27–33'), zl('st', 57, 'Rezept S. 57')],
      karten='Lernset Schaltungstheorie, Kapitel „5 Operationsverstärker“', ablauf=ABLAUF)

block('2027-01-05', 2, 'schaltungstheorie', 'Netzwerkgraph, Baum, KCL und KVL',
      'Du stellst mit einem Baum genau so viele Kirchhoff-Gleichungen auf, wie du brauchst.', [
          th('t1', 'Netzwerkgraph', 'S. 128–129'),
          th('t2', 'Baumkonzept', 'S. 129–130'),
          th('t3', 'KCL und KVL zu einem Baum', 'S. 130–134'),
          th('t4', 'Inzidenzmatrizen', 'S. 134–137'),
      ], [
          au('a1', 'altklausur', 'WS 25/26 W, Aufgabe 1', pdf=2, loesung=True),
          au('a2', 'altklausur', 'WS 21/22, Aufgabe 1 a bis f', pdf=2, loesung=True),
          au('a3', 'altklausur', 'Kurzfragen WS 22/23 W, Aufgabe 6', 'bonus', pdf=14, loesung=True),
      ], zfLinks=[zl('st', 37, 'Lange Zusammenfassung S. 37–39')],
      karten='Lernset Schaltungstheorie, Kapitel „2 Kirchhoff-Gesetze“ und „7 Allgemeine Analyseverfahren“', ablauf=ABLAUF)

block('2027-01-07', 1, 'schaltungstheorie', 'Reduzierte Knotenspannungsanalyse',
      'Du schreibst die Knotenleitwertsmatrix direkt aus dem Schaltplan hin. Das Thema Analyseverfahren kam in allen 16 Altklausuren vor.', [
          th('t1', 'Reduzierte Knotenspannungsanalyse', 'S. 150–153'),
          th('t2', 'Direktes Aufstellen der Knotenleitwertsmatrix', 'S. 153–155'),
      ], [
          au('a1', 'altklausur', 'WS 23/24, Aufgabe 1', pdf=2, loesung=True),
          au('a2', 'altklausur', 'WS 21/22 W, Aufgabe 1 a bis d und f', pdf=2, loesung=True),
          au('a3', 'altklausur', 'Kurzfragen WS 23/24, Aufgabe 6 ohne f, g und h', 'bonus', pdf=15, loesung=True),
      ], zfLinks=[zl('st', 41, 'Lange Zusammenfassung S. 41–43'), zl('st', 57, 'Rezept S. 57')],
      karten='Lernset Schaltungstheorie, Kapitel „7 Allgemeine Analyseverfahren“',
      ablauf=ABLAUF + ' Kapitel 7.10 (Quellenumwandlung, Dualwandlung, Nulloreinbau) gehört nicht zu diesem Block.')

# ---------------------------------------------------------------- Computertechnik / Programmieren
PK = 'Probeklausur'
block('2026-12-28', 2, 'computertechnik', 'Zahlendarstellung und arithmetische Schaltungen',
      'Du rechnest sicher zwischen Zahlensystemen um und verstehst, wie Hardware addiert und multipliziert.', [
          th('t1', 'Zahlensysteme und Zeichen', 'Kap. 2.1–2.3, S. 16–25', 'Zwischen Binär, Hexadezimal, Oktal und Dezimal umrechnen, auch mit Nachkommastellen.'),
          th('t2', 'Zweierkomplement und Überlauf', 'Kap. 2.4, S. 26–46', 'Negative Zahlen im Zweierkomplement darstellen und Überlauf bei Addition erkennen.'),
          th('t3', 'Gleitkommazahlen nach IEEE 754', 'Kap. 2.5, S. 46–54', 'Eine Dezimalzahl in das 32-Bit-Format kodieren und zurückrechnen.'),
          th('t4', 'Addierer: Ripple-Carry und Carry-Look-Ahead', 'Kap. 3.2–3.5, S. 66–81', 'Halb- und Volladdierer aufbauen und die Übertragsformeln des Carry-Look-Ahead aufstellen.'),
          th('t5', 'Multiplizierer und Flipflops', 'Kap. 3.1 und 3.7–3.8, S. 55–65 und 82–98', 'Multiplexer, Flipflops und Register kennen und den kombinatorischen Multiplizierer nachvollziehen.'),
      ], [
          au('a1', 'probeklausur', f'{PK} 1, Aufgabe 2: Darstellung von Zahlen und Zeichen', pdf=3, loesung=True, themen=['t2', 't3']),
          au('a2', 'probeklausur', f'{PK} 1, Aufgabe 3: Arithmetische Schaltungen', pdf='4–9', loesung=True, themen=['t4', 't5']),
          au('a3', 'probeklausur', f'{PK} 2, Aufgabe 2: Darstellung von Zahlen und Zeichen', pdf=3, loesung=True, themen=['t1', 't2', 't3']),
          au('a4', 'probeklausur', f'{PK} 2, Aufgabe 3: Arithmetische Schaltungen', 'bonus', pdf='4–10', loesung=True, themen=['t4', 't5']),
          au('a5', 'probeklausur', f'{PK} 3, Aufgabe 2 und 3', 'bonus', pdf='3–10', loesung=True),
          au('a6', 'karten', 'Berechnungs-Karten zu Zweierkomplement, IEEE 754 und Carry-Look-Ahead (Lernset Computertechnik)', 'bonus'),
          au('a7', 'altklausur', 'Digitaltechnik WS 12/13 W, Aufgabe 1 (Zweierkomplement, IEEE 754)', 'bonus', quelle='gleicher Stoff wie hier'),
          au('a8', 'altklausur', 'Digitaltechnik WS 11/12 W, Aufgabe 1', 'bonus', quelle='gleicher Stoff wie hier'),
      ], zfLinks=[zl('ct', 2, 'Zusammenfassung S. 2–7 (Kapitel 2 und 3)'), zl('ct', 16, 'Spickzettel S. 16')],
      karten='Lernset Computertechnik, Kapitel „2 Darstellung von Zahlen und Zeichen“ und „3 Arithmetische Schaltungen“',
      ablauf=ABLAUF + ' Probeklausur 5 bleibt für Februar als frische Generalprobe übrig.')

block('2027-01-02', 1, 'programmieren', 'Funktionen und Programmaufbau',
      'Du verstehst den Weg vom Quellcode zum laufenden Programm und schreibst eigene Funktionen in C.', [
          th('t1', 'Programmausführung und Speicher', 'Kap. 2.1–2.6, S. 20–34'),
          th('t2', 'Toolchain: Präprozessor, Compiler, Linker', 'Kap. 3.2, S. 51–68'),
          th('t3', 'Shell und git', 'Kap. 2.7 und 3.3, S. 34–50 und 69–72'),
          th('t4', 'Funktionen, Parameter, Rückgabewert', 'Kap. 4.1–4.5, S. 73–87'),
          th('t5', '`printf`, Escaping, Kommentare', 'Kap. 4.6–4.8, S. 88–111'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 04.05 a–d: `main`, `return`, Rückgabewert und Befehlsverkettung in der Shell', quelle='Skript S. 83–87', details=PRH_A),
          au('a2', 'praktikum', 'Programmieraufgaben 04.06 a–l: `printf`, Umwandlungsspezifizierer, Integer Promotion, Längenangabe `hh`', quelle='Skript S. 88–97'),
          au('a4', 'praktikum', 'Programmieraufgaben 04.06 m–w: Längenangaben, Breite, Genauigkeit, Flags, `%n`', quelle='Skript S. 98–105'),
          au('a3', 'praktikum', 'Programmieraufgaben 04.07 a–c Escaping und 04.08 a Kommentare', 'bonus', quelle='Skript S. 106–111'),
      ], zfLinks=[zl('pr24', 1, 'Zusammenfassung Kapitel 2–4'), zl('praufg', 3, 'Programmieraufgaben 04: was zu tun ist (S. 3–11)'), zl('prsyn', 6, 'C-Syntax: printf (S. 6)')],
      karten='Lernset Programmierpraktikum, Kapitel 2 bis 4, dazu „Funktionen, Arrays, Zeiger, Strukturen“', ablauf=ABLAUF + ' Skriptseiten sind die gedruckten im Skript „Programmieren in C“, die PDF-Seite ist jeweils 12 kleiner.')

block('2027-01-05', 1, 'computertechnik', 'Universalrechner, Befehlssätze und MMIX',
      'Du liest und schreibst kurze MMIX-Programme und weißt, was der Prozessor dabei tut.', [
          th('t1', 'Universalrechner und Befehlsablauf', 'Kap. 4, S. 119–142'),
          th('t2', 'Befehlssatz-Klassen: CISC, RISC, Adressmaschinen', 'Kap. 5, S. 143–145'),
          th('t3', 'MMIX-Register und Speicher', 'Kap. 6.1–6.3, S. 146–174'),
          th('t4', 'Lade-, Speicher- und Rechenbefehle', 'Kap. 6.5, S. 193–235'),
          th('t5', 'Verzweigungen', 'Kap. 6.5, S. 236–246'),
          th('t6', 'Funktionsaufruf und Stack', 'Kap. 6.5–6.6, S. 247–280'),
      ], [
          au('a1', 'probeklausur', f'{PK} 1, Aufgabe 4: Universalrechner', pdf=10, loesung=True),
          au('a2', 'probeklausur', f'{PK} 1, Aufgabe 5: Befehlssätze', pdf=11, loesung=True),
          au('a3', 'probeklausur', f'{PK} 1, Aufgabe 6: MMIX', pdf='12–15', loesung=True),
          au('a4', 'probeklausur', f'{PK} 2, Aufgabe 5: MMIX', pdf='12–15', loesung=True),
          au('a5', 'probeklausur', f'{PK} 3, Aufgaben 4 bis 6', 'bonus', pdf='11–17', loesung=True),
          au('a6', 'probeklausur', f'{PK} 4, Aufgaben 4 und 5', 'bonus', pdf='9–15', loesung=True),
          au('a7', 'karten', 'Berechnungs-Karten und MMIX-Codebeispiele aus dem Lernset Computertechnik', 'bonus'),
      ], zfLinks=[zl('ct', 7, 'Zusammenfassung S. 7–13 (Kapitel 4 bis 6)')],
      karten='Lernset Computertechnik, Kapitel „4 Universalrechner“, „5 Befehlssätze und deren Klassifikation“, „6 MMIX-Prozessor“', ablauf=ABLAUF)

block('2027-01-08', 1, 'programmieren', 'Datentypen und Variablen',
      'Du wählst den richtigen Datentyp und weißt, wie Werte im Speicher liegen.', [
          th('t1', 'Objekt, Deklaration, Definition', 'Kap. 5.1–5.3, S. 112–116'),
          th('t2', 'Ganzzahl- und Gleitkommatypen', 'Kap. 5.4, S. 117–131'),
          th('t3', 'Literale, Präfixe, Suffixe', 'Kap. 5.6, S. 136–147'),
          th('t4', 'Zeichenketten im Speicher', 'Kap. 5.6, S. 152–156'),
          th('t5', 'Zeichenkodierung (UTF-8, UTF-16)', 'Kap. 5.6, S. 148–151'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 05.04 a–g: `sizeof` der Ganzzahl- und Gleitkommatypen, `unsigned`, `bool`', quelle='Skript S. 120–124', details=PRH_A),
          au('a4', 'praktikum', 'Programmieraufgaben 05.04 h–p: `_BitInt`, `_Complex`, Dezimaltypen, 1,21 als `double`', 'bonus', quelle='Skript S. 125–131'),
          au('a2', 'praktikum', 'Programmieraufgabe 05.05 a: Bezeichner und Schlüsselwörter', quelle='Skript S. 134'),
          au('a3', 'praktikum', 'Programmieraufgaben 05.06 a–i: Ganzzahl-Literale, Zifferntrenner, Präfixe, Suffixe', quelle='Skript S. 136–143'),
          au('a5', 'praktikum', 'Programmieraufgaben 05.06 j–m: Gleitkomma-Literale, Zeichen und Zeichenketten', quelle='Skript S. 145–156'),
      ], zfLinks=[zl('pr5', 1, 'Zusammenfassung Kapitel 5'), zl('praufg', 12, 'Programmieraufgaben 05: was zu tun ist (S. 12–18)')],
      karten='Lernset Programmierpraktikum, Kapitel 5, dazu „Variablen und Datentypen“ und „Literale und Zeichen“', ablauf=ABLAUF + ' Skriptseiten sind die gedruckten im Skript „Programmieren in C“, die PDF-Seite ist jeweils 12 kleiner.')

# ---------------------------------------------------------------- Programmieren und Mikrocontroller aus den Skripten (Ruhetage umgebaut)
PRA = ABLAUF + ' Seiten sind die gedruckten im Skript „Programmieren in C“, die PDF-Seite ist jeweils 12 kleiner. Laut Skript (Kap. 1.4) zählt, dass du die Aufgaben unter Zeitdruck fehlerfrei nachprogrammieren kannst: erst ohne Vorlage, mit Uhr.'

block('2026-12-26', 1, 'programmieren', 'Ausdrücke und Operatoren',
      'Du sagst die Ausgabe kurzer Ausdrücke sicher voraus: Arithmetik, Vergleiche, logische und Bit-Operatoren.', [
          th('t1', 'Ausdrücke, Auswertungsreihenfolge, Arithmetik', 'Kap. 7.1–7.4, S. 213–225', 'Ganzzahldivision, Modulo und Vorzeichen in Ausdrücken richtig auswerten.'),
          th('t2', 'Inkrement, Vergleich, logische Operatoren', 'Kap. 7.4, S. 226–230', 'Prä- und Postinkrement unterscheiden, Gleitkommazahlen nicht mit `==` vergleichen, Kurzschlussauswertung erklären.'),
          th('t3', 'Bitoperatoren', 'Kap. 7.4, S. 230–233', 'Einzelne Bits mit Masken setzen, löschen und umschalten, Bits verschieben.'),
          th('t4', 'Bedingungsoperator und `sizeof`', 'Kap. 7.4, S. 234–235'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 07.04 a–c: Multiplikation, Modulo, Vorzeichen', quelle='Skript S. 223–225', themen=['t1'], details=PRH_A),
          au('a2', 'praktikum', 'Programmieraufgaben 07.04 d–j: Inkrement, Vergleiche, Kurzschlussauswertung', quelle='Skript S. 226–230', themen=['t2']),
          au('a3', 'praktikum', 'Programmieraufgaben 07.04 k–m: Bits setzen, löschen, ändern und Halbbytes vertauschen', quelle='Skript S. 231–233', themen=['t3']),
          au('a4', 'praktikum', 'Programmieraufgaben 07.04 n–o: Bedingungsoperator und Funktion `sign`', quelle='Skript S. 234–235', themen=['t4']),
      ], karten='Lernset Programmierpraktikum, Kapitel „Operatoren“', ablauf=PRA)

block('2026-12-26', 2, 'computertechnik', 'Mikrocontroller: Ports, Interrupts, Timer',
      'Du steuerst Ein- und Ausgänge über die Spezialregister und erklärst, wie ein Interrupt den Programmablauf unterbricht.', [
          th('t1', 'ATmega1284p, Breadboard und Toolchain', 'Mikrocontroller Kap. 1, S. 5–19'),
          th('t2', 'Spezialregister DDRn, PORTn, PINn und bitweiser Zugriff', 'Mikrocontroller Kap. 2.1–2.2, S. 20–22', 'Für einen Pin sagen, welches Bit in welchem Register gesetzt werden muss.'),
          th('t3', 'Compilieren und Linken, Wortbreiten, `volatile`', 'Mikrocontroller Kap. 2.3–2.5, S. 23–33'),
          th('t4', 'Blinken, Entprellen, Polling', 'Mikrocontroller Kap. 2.6–2.8, S. 34–40'),
          th('t5', 'Interrupts: Vektoren, ISR, SREG, EIMSK, EICRA, EIFR', 'Mikrocontroller Kap. 3.1–3.4, S. 41–49', 'Polling und Interrupt vergleichen und einen externen Interrupt konfigurieren.'),
          th('t6', 'Drehgeber, Timer-Interrupts, PWM', 'Mikrocontroller Kap. 3.5–3.8, S. 50–73'),
      ], [
          au('a1', 'praktikum', 'Mikrocontroller-Aufgaben 01_led und 02_datentypen', quelle='Mikrocontroller S. 23–32', themen=['t2', 't3'], details=UC_HINWEIS),
          au('a2', 'praktikum', 'Mikrocontroller-Aufgaben 03_led_blinken_schleife und 04_taster_pollen', quelle='Mikrocontroller S. 34–40', themen=['t4']),
          au('a3', 'praktikum', 'Mikrocontroller-Aufgaben 05_reset_int und 06_taster_int1', quelle='Mikrocontroller S. 43–48', themen=['t5']),
          au('a4', 'praktikum', 'Mikrocontroller-Aufgaben 07_drehgeber_taster_int0_int1 bis 10_drehgeber_LED_Frequenz', 'bonus', quelle='Mikrocontroller S. 53–62', themen=['t6']),
          au('a5', 'praktikum', 'Mikrocontroller-Aufgabe 11_drehgeber_servo: Servo mit PWM', 'bonus', quelle='Mikrocontroller S. 63–73', themen=['t6']),
      ], ablauf=ABLAUF + ' Laut Programmier-Skript (Kap. 1.5) wird Mikrocontroller im Teil Computertechnik geprüft und hat einen deutlich kleineren Anteil. Das LCD-Kapitel (Mikrocontroller Kap. 4) ist hier nicht eingeplant.')

block('2027-01-04', 1, 'programmieren', 'Funktionen, call by reference und `scanf`',
      'Du schreibst Funktionen mit Parametern und Zeigern und liest Eingaben sicher mit `scanf` ein.', [
          th('t1', 'Parameter und Rückgabewert', 'Kap. 6.1, S. 185–186'),
          th('t2', 'Deklaration, Definition, Vorwärtsdeklaration', 'Kap. 6.2, S. 187–193'),
          th('t3', 'Argumente und Parameter zuordnen', 'Kap. 6.3, S. 194'),
          th('t4', 'Call by value und call by reference', 'Kap. 6.4, S. 195–199', 'Erklären, warum eine Funktion eine Variable des Aufrufers nur über ihre Adresse ändern kann.'),
          th('t5', '`scanf`: Spezifizierer, Breite, Eingabepuffer', 'Kap. 6.5, S. 200–212', 'Vorhersagen, was nach einer Eingabe im Puffer bleibt, und Puffergrenzen mit der Breite absichern.'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 06.01 a und 06.02 a–e: Funktion `times2`, Vorwärtsdeklaration, Mehrfachdefinition, `_Generic`', quelle='Skript S. 186–193', themen=['t1', 't2'], details=PRH_A),
          au('a2', 'praktikum', 'Programmieraufgaben 06.03 a und 06.04 a–d: Parameterreihenfolge, call by value, call by reference', quelle='Skript S. 194–198', themen=['t3', 't4']),
          au('a3', 'praktikum', 'Programmieraufgaben 06.05 a–e: Werte und Zeichenketten mit `scanf` einlesen', quelle='Skript S. 202–203', themen=['t5']),
          au('a4', 'praktikum', 'Programmieraufgaben 06.05 f–j: Eingabepuffer, Breite, einzelne Zeichen', quelle='Skript S. 206–209', themen=['t5']),
          au('a5', 'praktikum', 'Programmieraufgaben 06.05 k–m: mehrere Spezifizierer, Zuweisungsunterdrückung', quelle='Skript S. 210–212', themen=['t5']),
      ], karten='Lernset Programmierpraktikum, Kapitel „printf, scanf, Escapes“ und „Funktionen, Arrays, Zeiger, Strukturen“', ablauf=PRA)

block('2027-01-04', 2, 'programmieren', 'Typumwandlung, Zeiger, `const`',
      'Du sagst voraus, wann C still umwandelt, und rechnest sicher mit Adressen und Zeigern.', [
          th('t1', 'Implizite Typumwandlung', 'Kap. 5.7, S. 157–161', 'Integer Promotion und die übliche arithmetische Umwandlung in einem Ausdruck erkennen.'),
          th('t2', 'Explizite Typumwandlung (Cast)', 'Kap. 5.7, S. 162–163'),
          th('t3', 'Adress- und Dereferenzierungsoperator, Zeigervariable', 'Kap. 5.8, S. 164–168'),
          th('t4', 'Nullzeiger, Zeigerarithmetik, Byte-Reihenfolge', 'Kap. 5.8, S. 169–178', 'Den Abstand zweier Zeiger in Objekten und in Bytes angeben.'),
          th('t5', 'Typqualifizierer `const` und `volatile`', 'Kap. 5.9, S. 179–184'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 05.07 a–g: implizite Umwandlung, Cast auf `short`, Funktion `runden`', quelle='Skript S. 159–163', themen=['t1', 't2'], details=PRH_A),
          au('a2', 'praktikum', 'Programmieraufgaben 05.08 a–f: Adressen, Dereferenzieren, Zeiger auf `double`, `sizeof` von Zeigern', quelle='Skript S. 164–168', themen=['t3']),
          au('a3', 'praktikum', 'Programmieraufgaben 05.08 g–l: Nullzeiger, Zeigerabstand, Byte-Reihenfolge', quelle='Skript S. 169–173', themen=['t4']),
          au('a4', 'praktikum', 'Programmieraufgaben 05.09 a–f: `const` mit Zeigern, `volatile` im Maschinencode', 'bonus', quelle='Skript S. 179–183', themen=['t5']),
      ], karten='Lernset Programmierpraktikum, Kapitel „Funktionen, Arrays, Zeiger, Strukturen“', ablauf=PRA)

block('2027-01-13', 1, 'programmieren', 'Kontrollstrukturen',
      'Du schreibst Verzweigungen und Schleifen ohne Nachschlagen und deckst alle Fälle ab.', [
          th('t1', '`if`, `else` und `switch`', 'Kap. 8.1–8.2, S. 237–246', 'Alle Fälle einer Verzweigung abdecken und `break` im `switch` richtig setzen.'),
          th('t2', 'Schleifen, `break`, `continue`', 'Kap. 8.3–8.6, S. 247–256', '`while`, `do-while` und `for` ineinander umschreiben.'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 08.01 a–b: `if`/`else` und quadratische Gleichung', quelle='Skript S. 238–240', themen=['t1'],
             details='Bei 08.01 b alle Fälle prüfen, die das Skript unter der Aufgabe aufzählt.'),
          au('a2', 'praktikum', 'Programmieraufgaben 08.02 a–c: `switch` und Taschenrechner', quelle='Skript S. 242–245', themen=['t1']),
          au('a3', 'praktikum', 'Programmieraufgaben 08.03 a, c, 08.04 a–b, 08.05 a–d, 08.06 a–b: Schleifen', quelle='Skript S. 247–256', themen=['t2']),
          au('a4', 'praktikum', 'Programmieraufgabe 08.03 b: `while`-Schleife im Maschinencode', 'bonus', quelle='Skript S. 248–249', themen=['t2']),
      ], karten='Lernset Programmierpraktikum, Kapitel „Kontrollstrukturen“', ablauf=PRA)

block('2027-01-13', 2, 'programmieren', 'Arrays',
      'Du legst Arrays an, durchläufst sie in Funktionen und rechnest Adressen mehrdimensionaler Arrays aus.', [
          th('t1', 'Deklaration und Initialisierung', 'Kap. 9.1–9.2, S. 257–260'),
          th('t2', 'Adress-Arithmetik und mehrdimensionale Arrays', 'Kap. 9.3, S. 261–265', 'Die Adresse eines Elements aus Startadresse, Index und Elementgröße berechnen.'),
          th('t3', 'Ende-Markierung, `argc` und `argv`', 'Kap. 9.4, S. 266–273'),
          th('t4', 'Arrays an Funktionen übergeben', 'Kap. 9.5, S. 274–287', 'Ein Array mit Länge an eine Funktion geben und darin ändern.'),
          th('t5', 'Arrays kopieren, geschachtelte Schleifen', 'Kap. 9.6, S. 288–290'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 09.02 a–b und 09.03 a–g: Initialisierung, Adressen, mehrdimensionale Arrays', quelle='Skript S. 260–265', themen=['t1', 't2'], details=PRH_A),
          au('a2', 'praktikum', 'Programmieraufgaben 09.04 a–k: `argc`, `argv`, `atoi`, Eingabe in ein `char`-Array', quelle='Skript S. 267–273', themen=['t3']),
          au('a3', 'praktikum', 'Programmieraufgaben 09.05 a–e: Vektor einlesen, Skalarprodukt, `negate_evens`, `square_odd`, `zero_negatives`', quelle='Skript S. 274–281', themen=['t4']),
          au('a4', 'praktikum', 'Programmieraufgaben 09.05 f–i: Zahl als Binär- und Hex-String, `float` binär, römische Zahlen', quelle='Skript S. 282–287', themen=['t4']),
          au('a5', 'praktikum', 'Programmieraufgaben 09.06 a–d: Arrays kopieren, Duplikate', quelle='Skript S. 288–290', themen=['t5']),
      ], karten='Lernset Programmierpraktikum, Kapitel „Funktionen, Arrays, Zeiger, Strukturen“', ablauf=PRA)

block('2027-01-14', 1, 'programmieren', 'Zeichenketten und Strukturen',
      'Du schreibst die Standardfunktionen für Zeichenketten selbst und arbeitest mit Strukturen.', [
          th('t1', 'Zeichenketten mit eigenen Funktionen bearbeiten', 'Kap. 9.7, S. 291–304', '`strlen`, `strcpy`, `strcat`, `strcmp`, `strchr` und `strrchr` ohne Bibliothek schreiben.'),
          th('t2', '`sscanf` und Dateien einlesen', 'Kap. 9.7, S. 305–307'),
          th('t3', 'Strukturen definieren und darauf zugreifen', 'Kap. 10.1–10.2, S. 308–312'),
          th('t4', 'Alignment und Padding', 'Kap. 10.3, S. 313–317', 'Die Größe einer Struktur mit Füllbytes bestimmen.'),
          th('t5', 'Array von Strukturen', 'Kap. 10.4, S. 318–319'),
      ], [
          au('a1', 'praktikum', 'Programmieraufgaben 09.07 a–d: `my_strlen`, `my_strcpy`, `my_strcat`, `my_strcmp`', quelle='Skript S. 291–294', themen=['t1'], details=PRH_A),
          au('a2', 'praktikum', 'Programmieraufgaben 09.07 e–i: `strchr`, `strrchr`, `strcspn`, `strspn`, `strpbrk`, `my_2nd_strrchr`, `strrcnxchng`', quelle='Skript S. 295–304', themen=['t1']),
          au('a3', 'praktikum', 'Programmieraufgaben 09.07 j–k: CSV-Zeile mit `sscanf` zerlegen, Datei lesen', 'bonus', quelle='Skript S. 305–307', themen=['t2']),
          au('a4', 'praktikum', 'Programmieraufgaben 10.01 a und 10.02 a–b: Struktur `Song`, Initialisierer-Liste', quelle='Skript S. 311–312', themen=['t3']),
          au('a5', 'praktikum', 'Programmieraufgaben 10.03 a–b und 10.04 a: Padding und Array von Strukturen', quelle='Skript S. 314–319', themen=['t4', 't5']),
      ], karten='Lernset Programmierpraktikum, Kapitel „Funktionen, Arrays, Zeiger, Strukturen“', ablauf=PRA)

# ---------------------------------------------------------------- Analysis 1
HEFT = 'Heft GOP 1'
block('2027-01-01', 1, 'analysis', 'Induktion, Supremum, komplexe Zahlen',
      'Du führst Induktionsbeweise sauber in drei Schritten und rechnest sicher mit komplexen Zahlen.', [
          th('t1', 'Vollständige Induktion', None, 'Anfang, Annahme und Schritt sauber trennen und die Annahme im Schritt sichtbar benutzen.', [zl('anrez', 3, 'Rezepte 2.1–2.7 (S. 3–5)')]),
          th('t2', 'Supremum, Infimum, Maximum, Minimum', None, 'Schranken einer Menge bestimmen und begründen, ob sup und inf angenommen werden.', [zl('anrez', 10, 'Rezept 5.1 (S. 10)')]),
          th('t3', 'Komplexe Zahlen kartesisch und polar', None, 'Zwischen $a+bi$ und $r\\,e^{i\\varphi}$ umrechnen, dabei den Quadranten beachten.', [zl('anrez', 13, 'Rezepte 8.1–8.6 (S. 13–14)')]),
          th('t4', 'Potenzen und Wurzeln in ℂ', None, 'Hohe Potenzen mit Moivre berechnen und alle $n$ Lösungen von $z^n=w$ angeben.', [zl('anrez', 15, 'Rezepte 8.7–8.9 (S. 15)')]),
      ], [
          au('a1', 'altklausur', 'WS 22/23 W, Aufgabe 8', pdf=8, loesung=True, quelle=HEFT, themen=['t1']),
          au('a2', 'altklausur', 'WS 23/24, Aufgabe 9', pdf=12, loesung=True, quelle=HEFT),
          au('a3', 'altklausur', 'WS 22/23, Aufgaben 2.1 und 2.2', pdf=4, loesung=True, quelle=HEFT),
          au('a4', 'altklausur', 'WS 22/23 W, Aufgabe 2.1', pdf=8, loesung=True, quelle=HEFT),
          au('a5', 'altklausur', 'WS 25/26 W, Aufgaben 7.1 und 7.2', pdf=32, loesung=True, quelle=HEFT),
          au('a6', 'altklausur', 'WS 23/24 W, Aufgabe 7', 'bonus', pdf=16, loesung=True, quelle=HEFT),
          au('a7', 'altklausur', 'WS 24/25, Aufgaben 2.1 und 2.2', 'bonus', pdf=20, loesung=True, quelle=HEFT),
          au('a8', 'zentraluebung', 'Z 2.1, Z 2.2, Z 3.2, Z 4.3 bis 4.6', 'bonus', quelle='Register im Rezeptbuch S. 24'),
          au('a9', 'tutor', 'Gruppenübung G 2.1, G 2.2, G 3.3, G 4.3 bis 4.6', 'bonus', quelle='Register im Rezeptbuch S. 24'),
      ], zfLinks=[zl('an12', 1, 'Zusammenfassung Kapitel 1–2, S. 1–12')], ablauf=ABLAUF)

block('2027-01-03', 2, 'analysis', 'Folgen und Reihen',
      'Du berechnest Grenzwerte und entscheidest mit dem passenden Kriterium, ob eine Reihe konvergiert.', [
          th('t1', 'Grenzwertbegriff', None, None, [zl('anrez', 16, 'Rezept 9.1 (S. 16)')]),
          th('t2', 'Grenzwerte berechnen', None, None, [zl('anrez', 16, 'Rezepte 9.2–9.6 (S. 16–17)')]),
          th('t3', 'Rekursive Folgen', None, None, [zl('anrez', 17, 'Rezept 9.7 (S. 17)')]),
          th('t4', 'Reihen und Konvergenzkriterien', None, None, [zl('anrez', 19, 'Rezepte 10.1 und 10.2 (S. 19)')]),
      ], [
          au('a1', 'altklausur', 'WS 22/23, Aufgaben 4.1, 4.2, 3 und 9', pdf=4, loesung=True, quelle=HEFT),
          au('a2', 'altklausur', 'WS 25/26 W, Aufgaben 3.1 und 6', pdf=32, loesung=True, quelle=HEFT),
          au('a3', 'altklausur', 'WS 22/23 W, Aufgaben 2.2, 3.2, 4.2 bis 4.4', 'bonus', pdf=8, loesung=True, quelle=HEFT),
          au('a4', 'altklausur', 'WS 24/25, Aufgaben 1.2, 1.3 und 3.3', 'bonus', pdf=20, loesung=True, quelle=HEFT),
          au('a5', 'zentraluebung', 'Z 5.1 bis 5.4', 'bonus', quelle='Register im Rezeptbuch S. 24'),
          au('a6', 'tutor', 'Gruppenübung G 5.1 bis 5.4', 'bonus', quelle='Register im Rezeptbuch S. 24'),
      ], zfLinks=[zl('an12', 12, 'Zusammenfassung Kapitel 1–2, S. 12–16'), zl('anrez', 16, 'Rezepte 9.1–9.11 (S. 16–18)')], ablauf=ABLAUF)

block('2027-01-06', 1, 'analysis', 'Stetigkeit und Potenzreihen',
      'Du begründest Nullstellen mit dem Zwischenwertsatz und bestimmst Konvergenzradien.', [
          th('t1', 'Funktionsgrenzwerte'),
          th('t2', 'Stetigkeit und stetige Fortsetzung'),
          th('t3', 'Zwischenwertsatz'),
          th('t4', 'Reihen in ℂ und komplexe Exponentialfunktion'),
          th('t5', 'Potenzreihen und Konvergenzradius'),
      ], [
          au('a1', 'altklausur', 'WS 22/23, Aufgaben 1.5 und 2.3', pdf=4, loesung=True, quelle=HEFT),
          au('a2', 'altklausur', 'WS 22/23 W, Aufgabe 5', pdf=8, loesung=True, quelle=HEFT),
          au('a3', 'altklausur', 'WS 23/24 W, Aufgabe 5', pdf=16, loesung=True, quelle=HEFT),
          au('a4', 'altklausur', 'WS 24/25, Aufgabe 9.1', pdf=20, loesung=True, quelle=HEFT),
          au('a5', 'altklausur', 'WS 24/25, Aufgabe 8', 'bonus', pdf=20, loesung=True, quelle=HEFT),
          au('a6', 'altklausur', 'WS 24/25 W, Aufgaben 2.3 und 2.4', 'bonus', pdf=24, loesung=True, quelle=HEFT),
      ], zfLinks=[zl('an34', 1, 'Zusammenfassung Kapitel 3–4, S. 1–8')], ablauf=ABLAUF)

block('2027-01-08', 2, 'analysis', 'Differentialrechnung',
      'Du leitest sicher ab, findest Extrema und benutzt Mittelwertsatz und L’Hospital.', [
          th('t1', 'Ableitung und Rechenregeln'),
          th('t2', 'Extremstellen'),
          th('t3', 'Mittelwertsatz und Monotonie'),
          th('t4', 'Umkehrfunktion und Logarithmus'),
          th('t5', 'Regel von L’Hospital'),
      ], [
          au('a1', 'altklausur', 'WS 22/23, Aufgabe 8', pdf=4, loesung=True, quelle=HEFT),
          au('a2', 'altklausur', 'WS 23/24, Aufgaben 3 und 7', pdf=12, loesung=True, quelle=HEFT),
          au('a3', 'altklausur', 'WS 24/25, Aufgabe 3.1', pdf=20, loesung=True, quelle=HEFT),
          au('a4', 'altklausur', 'WS 22/23 W, Aufgabe 7', 'bonus', pdf=8, loesung=True, quelle=HEFT),
          au('a5', 'altklausur', 'WS 23/24 W, Aufgaben 2 und 6', 'bonus', pdf=16, loesung=True, quelle=HEFT),
          au('a6', 'altklausur', 'WS 24/25, Aufgabe 5', 'bonus', pdf=20, loesung=True, quelle=HEFT),
      ], zfLinks=[zl('an5', 1, 'Zusammenfassung Kapitel 5, S. 1–8'), zl('anrez', 20, 'Rezepte 11.1–11.14 (S. 20–23)')], ablauf=ABLAUF)

# ---------------------------------------------------------------- Lineare Algebra
LA_HINWEIS = 'Bei alten Klausuren gibt es keine offizielle Lösung. Laut Fachschaft sind die abgedruckten Prüfungen nur ein grober Anhaltspunkt, weil der Lehrstuhl gewechselt hat. Übungsblätter und Zentralübung zählen hier mehr.'
block('2027-01-02', 2, 'linalg', 'Gauß, LGS, lineare Unabhängigkeit',
      'Du löst jedes lineare Gleichungssystem, auch mit Parameter, und prüfst Vektoren auf Unabhängigkeit.', [
          th('t1', 'Vektoren und Skalarprodukt', 'Kap. 2–8'),
          th('t2', 'Gauß-Elimination und Rang', 'Kap. 2–8'),
          th('t3', 'Lösungsmenge in Parameterform', 'Kap. 2–8'),
          th('t4', 'LGS mit Parameter', 'Kap. 2–8'),
          th('t5', 'Lineare Unabhängigkeit', 'Kap. 2–8'),
      ], [
          au('a1', 'tutor', 'Übungsblatt 2, Aufgaben 1.1 und 1.2'),
          au('a2', 'tutor', 'Übungsblatt 3, Aufgaben 1.1 und 1.2'),
          au('a3', 'altklausur', 'WS 25/26 W, Aufgabe 1 a und b', pdf=72, loesung=True, quelle=HEFT),
          au('a4', 'altklausur', 'WS 24/25 W, Aufgabe 3', 'bonus', pdf=58, loesung=False, quelle=HEFT),
          au('a5', 'altklausur', 'WS 24/25, Aufgabe 1 a', 'bonus', pdf=54, loesung=False, quelle=HEFT),
          au('a6', 'zentraluebung', 'Z2, Aufgaben 1.1 bis 1.4', 'bonus'),
      ], zfLinks=[zl('la', 2, 'Zusammenfassung S. 2–5'), zl('larez', 4, 'Rezepte 2.1–4.6 (S. 4–9)')], ablauf=ABLAUF + ' ' + LA_HINWEIS)

block('2027-01-06', 2, 'linalg', 'Matrizen, Inverse, Unterräume, Rangsatz',
      'Du rechnest mit Matrizen und bestimmst Basis und Dimension von Kern und Spaltenraum.', [
          th('t1', 'Matrizenrechnung', 'Kap. 9–13'),
          th('t2', 'Inverse mit Gauß-Jordan', 'Kap. 9–13'),
          th('t3', 'Unterraum prüfen', 'Kap. 9–13'),
          th('t4', 'Kern, Zeilen- und Spaltenraum', 'Kap. 9–13'),
          th('t5', 'Rangsatz', 'Kap. 9–13'),
      ], [
          au('a1', 'altklausur', 'WS 25/26 W, Aufgabe 2 a', pdf=73, loesung=True, quelle=HEFT),
          au('a2', 'altklausur', 'WS 25/26 W, Aufgabe 4', pdf=74, loesung=True, quelle=HEFT),
          au('a3', 'tutor', 'Übungsblatt 4, Aufgabe 4.4'),
          au('a4', 'tutor', 'Übungsblatt 5, Aufgabe 5.1'),
          au('a5', 'altklausur', 'WS 22/23 W, Aufgabe 2 a und b', 'bonus', pdf=42, loesung=False, quelle=HEFT),
          au('a6', 'altklausur', 'WS 23/24, Aufgabe 2', 'bonus', pdf=47, loesung=False, quelle=HEFT),
          au('a7', 'zentraluebung', 'Z4, Aufgaben 4.1 bis 4.3, und Z5, Aufgaben 5.1 bis 5.4', 'bonus'),
      ], zfLinks=[zl('la', 5, 'Zusammenfassung S. 5–8'), zl('larez', 9, 'Rezepte 5.1–7.3 (S. 9–14)')], ablauf=ABLAUF + ' ' + LA_HINWEIS)

block('2027-01-09', 1, 'linalg', 'Abbildungen, Basiswechsel, Eigenwerte, Determinanten',
      'Du stellst Abbildungsmatrizen auf und berechnest Determinanten, Eigenwerte und Eigenvektoren.', [
          th('t1', 'Lineare Abbildungen, Kern und Bild', 'Kap. 14–18'),
          th('t2', 'Basiswechsel', 'Kap. 14–18'),
          th('t3', 'Eigenwerte und Eigenvektoren', 'Kap. 14–18'),
          th('t4', 'Diagonalisieren und Markov-Ketten', 'Kap. 14–18'),
          th('t5', 'Determinanten', 'Kap. 14–18'),
      ], [
          au('a1', 'altklausur', 'WS 25/26 W, Aufgabe 3', pdf='73–74', loesung=True, quelle=HEFT),
          au('a2', 'altklausur', 'WS 25/26 W, Aufgabe 2 c', pdf=73, loesung=True, quelle=HEFT),
          au('a3', 'altklausur', 'WS 25/26 W, Aufgabe 5', pdf=75, loesung=True, quelle=HEFT),
          au('a4', 'altklausur', 'WS 24/25 W, Aufgabe 2', 'bonus', pdf=58, loesung=False, quelle=HEFT),
          au('a5', 'altklausur', 'WS 24/25 W, Aufgabe 6 (Markov-Kette)', 'bonus', pdf=59, loesung=False, quelle=HEFT),
          au('a6', 'zentraluebung', 'Z6, Aufgaben 6.1 bis 6.4', 'bonus'),
      ], zfLinks=[zl('la', 8, 'Zusammenfassung S. 8–11'), zl('larez', 14, 'Rezepte 8.1–11.4 (S. 14–19)')],
      ablauf=ABLAUF + ' ' + LA_HINWEIS + ' Singulärwertzerlegung, Differentialgleichungen und Orthonormalbasen kamen in WS 25/26 dran, stehen aber noch nicht im Ferienplan.')

# ---------------------------------------------------------------- Digitaltechnik
AS = 'Aufgabenskript'
block('2027-01-07', 2, 'digitaltechnik', 'Boolesche Algebra, Normalformen, Logikminimierung',
      'Du bringst eine Funktion in Normalform und minimierst sie mit Karnaugh oder Quine-McCluskey.', [
          th('t1', 'Gesetze der Booleschen Algebra', 'S. 13–15 (PDF S. 23–25)'),
          th('t2', 'Kofaktoren und Shannon-Expansion', 'S. 16–17 (PDF S. 26–27)'),
          th('t3', 'KDNF und KKNF', 'S. 17–19 (PDF S. 27–29)'),
          th('t4', 'Karnaugh-Diagramm, DMF und KMF', 'S. 45–46 (PDF S. 55–56)'),
          th('t5', 'Quine-McCluskey und Überdeckungstabelle', 'Vorlesung Logikoptimierung Teil 3 (9.11.)'),
      ], [
          au('a1', 'altklausur', 'WS 24/25, Aufgabe 1', pdf=2, loesung=True, quelle='dt2425_exam.pdf'),
          au('a2', 'altklausur', 'WS 24/25, Aufgabe 2', pdf=3, loesung=True, quelle='dt2425_exam.pdf'),
          au('a3', 'altklausur', 'WS 25/26 W, Aufgabe 2', pdf=3, loesung=True, quelle='dt2526_exam_wdh.pdf'),
          au('a4', 'zentraluebung', 'ZÜ 5: Quine-McCluskey, Aufgaben 8 bis 10', pdf=18, loesung=True, quelle=AS, themen=['t5'],
             details='Lösung in der Musterlösung zu ZÜ 5. Deine Mitschrift dazu: Z_05_Mitschrift.'),
          au('a5', 'altklausur', 'WS 23/24, Aufgaben 1 und 2', 'bonus', pdf='2–3', loesung=True, quelle='dt2324_exam.pdf'),
          au('a6', 'altklausur', 'WS 25/26 W, Aufgabe 1', 'bonus', pdf=2, loesung=True, quelle='dt2526_exam_wdh.pdf'),
          au('a7', 'zentraluebung', 'ZÜ 1: De Morgan und Gesetze, Aufgaben 1 und 2', 'bonus', pdf=8, loesung=True, quelle=AS, themen=['t1']),
          au('a8', 'zentraluebung', 'ZÜ 2: Boolesche Funktionen, Kofaktoren, Expansion, Aufgaben 8 bis 14', 'bonus', pdf='9–10', loesung=True, quelle=AS, themen=['t2']),
          au('a9', 'zentraluebung', 'ZÜ 3: Entwurf einer Schaltung, KKNF und KDNF, Aufgaben 3 bis 7', 'bonus', pdf='8–9', loesung=True, quelle=AS, themen=['t3']),
          au('a10', 'zentraluebung', 'ZÜ 4: Nomenklatur und Karnaugh-Diagramm, Aufgaben 1 bis 7', 'bonus', pdf=17, loesung=True, quelle=AS, themen=['t4']),
          au('a11', 'tutor', 'TÜ 1: Boolesche Algebra, Aufgaben 1 und 2', 'bonus', pdf=30, loesung=True, quelle=AS, themen=['t1']),
          au('a12', 'tutor', 'TÜ 2 bis 4: Bereichsprüfung einer 4-Bit-Zahl', 'bonus', pdf='30 und 37', loesung=True, quelle=AS, themen=['t3', 't4']),
          au('a13', 'tutor', 'TÜ 5: Majority Gate', 'bonus', pdf=38, loesung=True, quelle=AS, themen=['t4']),
          au('a14', 'tutor', 'Extrablätter 1 bis 3: Boole', 'bonus', loesung=True, themen=['t1', 't2', 't3']),
          au('a15', 'tutor', 'Extrablätter 3 und 4: Minimierung', 'bonus', loesung=True, themen=['t4', 't5']),
      ], karten='Lernset Digitaltechnik, Kapitel 2.1, 2.2, 2.3 und 4.1', ablauf=ABLAUF + ' Skriptseiten aus dem Skript-Text (Teil II), die PDF-Seite ist jeweils 10 höher.')

block('2027-01-09', 2, 'digitaltechnik', 'MOSFET und CMOS',
      'Du bestimmst den Arbeitsbereich eines Transistors und entwirfst CMOS-Gatter.', [
          th('t1', 'Aufbau und Arbeitsbereiche des MOSFET', 'S. 23–30 (PDF S. 33–40)'),
          th('t2', 'CMOS-Inverter', 'S. 30–33 (PDF S. 40–43)'),
          th('t3', 'Verlustleistung', 'S. 36–38 (PDF S. 46–48)'),
          th('t4', 'Pull-Up- und Pull-Down-Netz entwerfen', 'S. 39 (PDF S. 49)'),
          th('t5', 'Verzögerungszeiten', 'S. 33–35 und 39 (PDF S. 43–45 und 49)'),
      ], [
          au('a1', 'altklausur', 'WS 25/26 W, Aufgaben 5 und 6', pdf='8–9', loesung=True, quelle='dt2526_exam_wdh.pdf'),
          au('a2', 'altklausur', 'WS 24/25, Aufgabe 3', pdf=5, loesung=True, quelle='dt2425_exam.pdf'),
          au('a3', 'altklausur', 'WS 24/25 W, Aufgabe 3', 'bonus', pdf=6, loesung=True, quelle='dt2425_exam_wdh.pdf'),
          au('a4', 'altklausur', 'WS 23/24, Aufgabe 6', 'bonus', pdf=8, loesung=True, quelle='dt2324_exam.pdf'),
          au('a5', 'aufgabenskript', 'Zentralübungsteil 2.1 MOSFET, Aufgaben 1 bis 6', 'bonus', pdf='11–12', themen=['t1'],
             details='In den Zentralübungen 1 bis 7 kam MOSFET noch nicht dran. Eine Musterlösung zu diesen Aufgaben liegt nicht vor.'),
          au('a6', 'aufgabenskript', 'Zentralübungsteil 2.2 CMOS-Inverter, Aufgaben 1 bis 9', 'bonus', pdf='13–15', themen=['t2', 't3', 't5']),
          au('a7', 'aufgabenskript', 'Zentralübungsteil 2.3 CMOS-Gatterentwurf, Aufgaben 1 und 2', 'bonus', pdf=16, themen=['t4']),
          au('a8', 'aufgabenskript', 'Tutorteil 2.1 bis 2.3: MOSFET, Sourceschaltung, Inverter, Gatterentwurf', 'bonus', pdf='31–36'),
      ], karten='Lernset Digitaltechnik, Kapitel 3.1, 3.2 und 3.3', ablauf=ABLAUF + ' Skriptseiten aus dem Skript-Text (Teil II), die PDF-Seite ist jeweils 10 höher.')

# ---------------------------------------------------------------- Ab 7.1.: Lücken aus der Prognose
UE = 'Übungsskript WS 26/27'
UE_HINWEIS = ' Das Übungsskript enthält keine Lösungen.'
block('2027-01-11', 1, 'schaltungstheorie', 'Nicht spannungsgesteuerte Elemente in der Knotenspannungsanalyse',
      'Du wandelst Quellen, Widerstände und Nulloren so um, dass die reduzierte Knotenspannungsanalyse funktioniert. Die Vorbereitung der KSA kam in 14 von 16 Altklausuren vor.', [
          th('t1', 'Quellenumwandlung', 'Kap. 7.10.1, S. 156–157'),
          th('t2', 'Ohm’sches Gesetz: Widerstand als Leitwert', 'Kap. 7.10.2, S. 157–158'),
          th('t3', 'Dualwandlung mit Gyrator', 'Kap. 7.10.3, S. 158–161'),
          th('t4', 'Nulloreinbau', 'Kap. 7.10.4, S. 161–162'),
          th('t5', 'Beispielschaltung', 'Kap. 7.11, S. 162–164'),
      ], [
          au('a1', 'altklausur', 'WS 24/25 W, Aufgabe 1', pdf='2–3', loesung=True),
          au('a2', 'altklausur', 'WS 23/24 W, Aufgabe 1 e bis h', pdf='3–4', loesung=True),
          au('a3', 'altklausur', 'WS 21/22, Aufgabe 1 g und h', 'bonus', pdf=4, loesung=True, themen=['t4']),
          au('a4', 'altklausur', 'WS 22/23, Aufgabe 1 e bis g', 'bonus', pdf='3–4', loesung=True, themen=['t3', 't4']),
          au('a5', 'altklausur', 'WS 19/20, Aufgabe 1 b und c, falls am 25.12. offen geblieben', 'bonus', pdf=2, loesung=True, themen=['t1', 't2']),
      ], zfLinks=[zl('st', 44, 'Lange Zusammenfassung S. 44–45')],
      karten='Lernset Schaltungstheorie, Kapitel „7 Allgemeine Analyseverfahren“', ablauf=ABLAUF)

block('2027-01-11', 2, 'computertechnik', 'Pipelining',
      'Du erkennst Konflikte in der MMIX-Pipeline und trägst die Pipeline-Register ein. Pipelining kam in allen 5 Probeklausuren vor.', [
          th('t1', 'Pipelining-Datenpfad', 'Kap. 7.1, S. 282–284'),
          th('t2', 'Datenkonflikte, Stall und Forwarding', 'Kap. 7.2, S. 285–293'),
          th('t3', 'Strukturkonflikte', 'Kap. 7.2, S. 294–295'),
          th('t4', 'Steuerungskonflikte', 'Kap. 7.2, S. 296–298'),
      ], [
          au('a1', 'probeklausur', f'{PK} 1, Aufgabe 7: Pipelining', pdf='16–17', loesung=True),
          au('a2', 'probeklausur', f'{PK} 2, Aufgabe 6: Pipelining', pdf='16–17', loesung=True, themen=['t2', 't3']),
          au('a3', 'probeklausur', f'{PK} 4, Aufgabe 6: Pipelining', pdf='16–17', loesung=True, themen=['t2', 't3']),
          au('a4', 'probeklausur', f'{PK} 3, Aufgabe 7: Pipelining', 'bonus', pdf='18–19', loesung=True),
          au('a5', 'probeklausur', f'{PK} 5, Aufgabe 6: Pipelining', 'bonus', pdf='16–17', loesung=True),
      ], zfLinks=[zl('ct', 14, 'Zusammenfassung S. 14–15 (Kapitel 7)')],
      karten='Lernset Computertechnik, Kapitel „7 Pipelining“', ablauf=ABLAUF)

block('2027-01-12', 1, 'schaltungstheorie', 'Eintore, Zweipolersatzschaltung und Dualität',
      'Du ersetzt eine lineare Quelle durch Thévenin oder Norton, addierst Kennlinien und zeichnest duale Schaltungen. Dualwandlung kam in 12 von 16 Altklausuren vor, Zweipolersatzschaltungen in 11.', [
          th('t1', 'Dualität von Eintoren', 'Kap. 3.2.4, S. 18–20'),
          th('t2', 'Eintorgrundschaltungen und Kennlinienaddition', 'Kap. 3.5, S. 27–34'),
          th('t3', 'Lineare Quellen', 'Kap. 3.6, S. 34–38'),
          th('t4', 'Dioden und stückweise lineare Widerstände', 'Kap. 3.4 und 3.7, S. 25–27 und 38–41'),
          th('t5', 'Duales Netzwerk', 'Kap. 8.1, S. 165–167'),
          th('t6', 'Zweipolersatzschaltungen', 'Kap. 8.3.2, S. 171–174'),
      ], [
          au('a1', 'altklausur', 'WS 24/25 W, Aufgabe 3: Zweipolersatzschaltung', pdf=6, loesung=True, themen=['t3', 't5', 't6']),
          au('a2', 'altklausur', 'WS 21/22, Aufgabe 2: Zweipolersatzschaltung', pdf=5, loesung=True, themen=['t2', 't3', 't6']),
          au('a3', 'altklausur', 'Kurzfragen WS 22/23, Aufgabe 7 d und e', pdf=14, loesung=True, themen=['t5', 't6']),
          au('a4', 'altklausur', 'WS 21/22 W, Aufgabe 4: Zweipolersatzschaltung', 'bonus', pdf=11, loesung=True, themen=['t5', 't6']),
          au('a6', 'uebung', 'Aufgaben 3.3 Dualwandlung, 3.4 Resistive Schaltungen und Dualität, 3.15 Dualität', 'bonus', pdf='14–15 und 25', quelle=UE, themen=['t1', 't5'], details=UE_HINWEIS.strip()),
          au('a7', 'uebung', 'Aufgaben 8.1 Zweipolersatzschaltung und Leistungsanpassung, 8.4 Mayer-Norton-Ersatzschaltbild', 'bonus', pdf='101 und 104', quelle=UE, themen=['t6'], details=UE_HINWEIS.strip()),
          au('a8', 'uebung', 'Aufgaben 3.11 Eintorverschaltungen, 3.14 Diodenkennlinien', 'bonus', pdf='22 und 25', quelle=UE, themen=['t2', 't4'], details=UE_HINWEIS.strip()),
      ], zfLinks=[zl('st', 8, 'Lange Zusammenfassung S. 8–9 (Dualität)'), zl('st', 46, 'Lange Zusammenfassung S. 46–49 (duales Netzwerk, Zweipolersatzschaltungen)')],
      karten='Lernset Schaltungstheorie, Kapitel „3 Resistive Eintore“ und „8 Netzwerkeigenschaften“', ablauf=ABLAUF)

block('2027-01-12', 2, 'computertechnik', 'Cache und Komponenten von Computersystemen',
      'Du zerlegst Adressen in Schlüssel, Rahmen und Byteauswahl und rechnest Zugriffszeiten aus. Dazu die Wissensfragen aus Aufgabe 1 der Probeklausuren.', [
          th('t1', 'Motivation, Speicherhierarchie, Begriffe', 'Kap. 8.1–8.3, S. 299–304'),
          th('t2', 'Direkt abgebildeter Cache', 'Kap. 8.4, S. 305–307'),
          th('t3', 'Voll- und set-assoziativer Cache', 'Kap. 8.5–8.6, S. 308–311'),
          th('t4', 'Komponenten: Festplatte, Netzteil, Harvard und von Neumann'),
      ], [
          au('a1', 'probeklausur', f'{PK} 1, Aufgabe 8: Cache', pdf=18, loesung=True, themen=['t1', 't2', 't3']),
          au('a2', 'probeklausur', f'{PK} 3, Aufgabe 8: Cachespeicher', pdf=20, loesung=True, themen=['t1', 't2']),
          au('a3', 'probeklausur', f'{PK} 5, Aufgabe 7: Cachespeicher', pdf=18, loesung=True, themen=['t1', 't2']),
          au('a4', 'probeklausur', f'{PK} 1 bis 5, jeweils Aufgabe 1: Komponenten Computer-Systeme', pdf=3, loesung=True, themen=['t4'],
             details='Im Computertechnik-Skript habe ich zu Festplatte, Netzteil und Grafikkarte kein Kapitel gefunden. Die Lösungen der Probeklausuren sind hier die Quelle.'),
          au('a5', 'probeklausur', f'{PK} 2 und 4, Cache-Aufgabe', 'bonus', pdf=18, loesung=True, themen=['t1', 't3']),
      ], zfLinks=[zl('ct', 15, 'Zusammenfassung S. 15–16 (Kapitel 8)')],
      karten='Lernset Computertechnik, Kapitel „8 Cache“', ablauf=ABLAUF)

block('2027-01-18', 1, 'schaltungstheorie', 'Reaktive Netzwerkelemente',
      'Du rechnest mit Ladung und Fluss, bestimmst Zeitverläufe und die gespeicherte Energie. Arbeit oder Energie kam in 10 von 16 Altklausuren vor.', [
          th('t1', 'Reaktive Eintore, Kennlinien und Beschreibungsformen', 'Kap. 9.1–9.2, S. 179–182'),
          th('t2', 'Dualität reaktiver Elemente', 'Kap. 9.3, S. 182–184'),
          th('t3', 'Eigenschaften: Linearität, Gedächtnis, Stetigkeit, Verlustfreiheit', 'Kap. 9.4.1–9.4.5, S. 184–189'),
          th('t4', 'Energiespeicherung', 'Kap. 9.4.6, S. 189–191'),
          th('t5', 'Zusammenschaltung, kapazitive und induktive Mehrtore', 'Kap. 9.5–9.6, S. 191–198'),
      ], [
          au('a1', 'altklausur', 'WS 23/24, Aufgabe 4: Nichtlineare Reaktanzen', pdf=10, loesung=True, themen=['t1', 't3', 't4']),
          au('a2', 'altklausur', 'WS 22/23 W, Aufgabe 4: Nichtlineare Induktivität', pdf=9, loesung=True, themen=['t1', 't2', 't4']),
          au('a3', 'altklausur', 'WS 25/26 W, Aufgabe 4: Zweitor mit Reaktanzen', pdf=9, loesung=True, themen=['t5']),
          au('a4', 'altklausur', 'WS 22/23, Aufgabe 2: Memristor als Batteriemodell', 'bonus', pdf=5, loesung=True, themen=['t1', 't4']),
          au('a5', 'altklausur', 'WS 24/25 W, Aufgabe 5: Reaktives Zweitor', 'bonus', pdf=10, loesung=True, themen=['t3', 't5']),
          au('a6', 'uebung', 'Aufgaben 9.3 und 9.6 Nichtlineare Induktivität, 9.8 Memristor', 'bonus', pdf='106, 109 und 111', quelle=UE, themen=['t1', 't4'], details=UE_HINWEIS.strip()),
          au('a7', 'uebung', 'Aufgaben 9.4 und 9.5 Kapazitives Zweitor, 9.7 Gyratorschaltung', 'bonus', pdf='107–110', quelle=UE, themen=['t2', 't5'], details=UE_HINWEIS.strip()),
          au('a8', 'altklausur', 'WS 19/20, Aufgabe 5: Reaktives Eintor (13 Punkte), der Rest der Klausur vom 25.12.', pdf='13–14', loesung=True, themen=['t1', 't3', 't4']),
      ], zfLinks=[zl('st', 50, 'Lange Zusammenfassung S. 50–55')],
      karten='Lernset Schaltungstheorie, Kapitel „9 Reaktive Netzwerkelemente“', ablauf=ABLAUF)

block('2027-01-18', 2, 'digitaltechnik', 'Kombinatorische Schaltnetze',
      'Du baust Multiplexer, Addierer und Komparatoren aus Gattern und bestimmst ihre Verzögerung.', [
          th('t1', 'Kombinatorisches Schaltnetz und Multiplexer', 'S. 46–47 (PDF S. 56–57)'),
          th('t2', 'Volladdierer und Ripple-Carry-Addierer', 'S. 47–49 (PDF S. 57–59)'),
          th('t3', 'Addierer/Subtrahierer und Barrel Shifter', 'S. 49 (PDF S. 59)'),
          th('t4', 'Komparatoren', 'S. 50 (PDF S. 60)'),
      ], [
          au('a1', 'altklausur', 'WS 25/26 W, Aufgabe 3: Kombinatorische Schaltung', pdf=4, loesung=True, quelle='dt2526_exam_wdh.pdf', themen=['t1']),
          au('a2', 'altklausur', 'WS 22/23, Aufgaben 3 und 5: Schaltungsentwurf und Timing', pdf='4 und 8', loesung=True, quelle='dt2223_exam.pdf', themen=['t2', 't4']),
          au('a3', 'zentraluebung', 'ZÜ 6: Multiplexer, Zentralübungsteil 3.2, Aufgaben 1 bis 7', pdf=19, loesung=True, quelle=AS, themen=['t1']),
          au('a4', 'zentraluebung', 'ZÜ 7: Addierer, Zentralübungsteil 3.2, Aufgaben 8 bis 13', pdf='20–21', loesung=True, quelle=AS, themen=['t2']),
          au('a5', 'altklausur', 'WS 23/24 W, Aufgabe 3: Schaltungsentwurf', 'bonus', pdf=6, loesung=True, quelle='dt2324_exam_wdh.pdf'),
          au('a6', 'altklausur', 'WS 21/22 W, Aufgabe 6: Parity mit Multiplexern', 'bonus', pdf=9, loesung=True, quelle='dt2122_exam_wdh.pdf', themen=['t1']),
          au('a7', 'tutor', 'TÜ 5: Multiplexer, Tutorteil 3.2, Aufgaben 1 und 2', 'bonus', pdf='39–40', loesung=True, quelle=AS, themen=['t1']),
          au('a8', 'tutor', 'Tutorteil 3.2, Aufgaben 3 bis 6: Addierer und Verzögerung', 'bonus', pdf='41–42', quelle=AS, themen=['t2'],
             details='Eine Musterlösung zu diesen Aufgaben liegt mir nicht vor.'),
      ], karten='Lernset Digitaltechnik, Kapitel 4.2', ablauf=ABLAUF + ' Skriptseiten aus dem Skript-Text (Teil II), die PDF-Seite ist jeweils 10 höher.')

block('2027-01-19', 1, 'schaltungstheorie', 'Komplexe Wechselstromrechnung',
      'Du rechnest mit Zeigern, gibst die Steady-State-Antwort im Zeitbereich an und bestimmst Wirk- und Blindleistung. Wechselstromrechnung kam in 15 von 16 Altklausuren vor.', [
          th('t1', 'Sinusförmige Erregung und eingeschwungener Zustand', 'Kap. 10.1, S. 199–201'),
          th('t2', 'Komplexe Zeigergrößen', 'Kap. 10.2, S. 201–207'),
          th('t3', 'Kirchhoff und Bauelemente in Zeigerdarstellung', 'Kap. 10.3, S. 207–209'),
          th('t4', 'Energie und Leistung', 'Kap. 10.4, ab S. 209'),
      ], [
          au('a1', 'altklausur', 'WS 23/24 W, Aufgabe 5', pdf=12, loesung=True),
          au('a2', 'altklausur', 'WS 25/26 W, Aufgabe 5: Überlagerung von Signalen', pdf=11, loesung=True, themen=['t1', 't2']),
          au('a3', 'altklausur', 'WS 22/23, Aufgabe 6', pdf=12, loesung=True, themen=['t1', 't2']),
          au('a4', 'altklausur', 'WS 23/24, Aufgabe 5', 'bonus', pdf=12, loesung=True),
          au('a5', 'altklausur', 'WS 22/23 W, Aufgabe 5', 'bonus', pdf=12, loesung=True, themen=['t2', 't4']),
          au('a8', 'altklausur', 'WS 19/20, Aufgabe 2 (14 Punkte), der Rest der Klausur vom 25.12.', pdf='4–5', loesung=True, themen=['t1', 't2']),
          au('a6', 'uebung', 'Aufgaben 10.1 Zeiger und Steady-State-Antwort, 10.2 Komplexe Leistung, 10.3 Zeigergrößen', 'bonus', pdf='115–116', quelle=UE, details=UE_HINWEIS.strip()),
          au('a7', 'uebung', 'Aufgaben 10.4 Knotenspannungsanalyse mit Zeigern, 10.5 GL-Glied', 'bonus', pdf='117–118', quelle=UE, themen=['t3'], details=UE_HINWEIS.strip()),
      ], zfLinks=[zl('st', 56, 'Lange Zusammenfassung S. 56–57'), zl('st', 57, 'Rezept S. 57')],
      karten='Lernset Schaltungstheorie, Kapitel „10 Komplexe Wechselstromrechnung“', ablauf=ABLAUF)

block('2027-01-19', 2, 'digitaltechnik', 'Schaltwerke: Timing und Pipelining',
      'Du findest den längsten und kürzesten Pfad, berechnest die maximale Taktfrequenz, prüfst die Hold-Bedingung und setzt Pipelineregister. Das kam in allen 10 Klausuren der letzten 5 Jahre vor.', [
          th('t1', 'Sequentielles Schaltwerk, Latch und Flip-Flop', 'S. 50–52 (PDF S. 60–62)'),
          th('t2', 'Zeitbedingungen: Setup und Hold', 'S. 53 (PDF S. 63)'),
          th('t3', 'Timing-Analyse: längster Pfad und maximale Taktfrequenz', 'S. 53–55 (PDF S. 63–65)'),
          th('t4', 'Pipelining, Latenz und Durchsatz', 'S. 55–56 (PDF S. 65–66)'),
          th('t5', 'Parallele Verarbeitung', 'S. 56–57 (PDF S. 66–67)'),
      ], [
          au('a1', 'altklausur', 'WS 24/25, Aufgabe 4: Sequenzielle Logik', pdf=6, loesung=True, quelle='dt2425_exam.pdf'),
          au('a2', 'altklausur', 'WS 25/26 W, Aufgabe 4: Sequentielle Schaltung', pdf=6, loesung=True, quelle='dt2526_exam_wdh.pdf'),
          au('a3', 'altklausur', 'WS 22/23, Aufgabe 4: Sequenzielle Logik', pdf=6, loesung=True, quelle='dt2223_exam.pdf'),
          au('a4', 'aufgabenskript', 'Zentralübungsteil 3.3, Aufgaben 1 bis 7', pdf='22–24', quelle=AS, themen=['t2', 't3', 't4'],
             details='Eine Musterlösung zu diesen Aufgaben liegt mir nicht vor.'),
          au('a5', 'altklausur', 'WS 23/24, Aufgabe 4: Sequenzielle Logik', 'bonus', pdf=6, loesung=True, quelle='dt2324_exam.pdf'),
          au('a6', 'altklausur', 'WS 21/22 W, Aufgabe 5: Pipelining', 'bonus', pdf=7, loesung=True, quelle='dt2122_exam_wdh.pdf'),
          au('a7', 'aufgabenskript', 'Tutorteil 3.3, Aufgaben 1 bis 4', 'bonus', pdf='43–44', quelle=AS, themen=['t1', 't3']),
      ], karten='Lernset Digitaltechnik, Kapitel 4.3', ablauf=ABLAUF + ' Skriptseiten aus dem Skript-Text (Teil II), die PDF-Seite ist jeweils 10 höher.')

block('2027-01-20', 2, 'digitaltechnik', 'Zustandsautomaten und Speicher',
      'Du unterscheidest Moore und Mealy, zeichnest Zustandsdiagramme und füllst Zeitdiagramme aus. Speicher kam zuletzt in WS 12/13 W dran und ist hier nur Bonus.', [
          th('t1', 'Endlicher Automat, Moore und Mealy', 'S. 57 (PDF S. 67)'),
          th('t2', 'Für die Praxis relevante FSMs', 'S. 58 (PDF S. 68)'),
          th('t3', 'Fallstudie Block Parity', 'S. 58–62 (PDF S. 68–72)'),
          th('t4', 'Adressierbarer Speicher: DRAM, SRAM, Flash', 'S. 67–76 (PDF S. 77–86)'),
      ], [
          au('a1', 'altklausur', 'WS 24/25, Aufgabe 5: FSM', pdf=8, loesung=True, quelle='dt2425_exam.pdf', themen=['t1']),
          au('a2', 'altklausur', 'WS 23/24, Aufgabe 5: FSM', pdf=7, loesung=True, quelle='dt2324_exam.pdf', themen=['t1']),
          au('a3', 'altklausur', 'WS 23/24 W, Aufgabe 5: FSM', pdf=9, loesung=True, quelle='dt2324_exam_wdh.pdf', themen=['t1']),
          au('a4', 'aufgabenskript', 'Zentralübungsteil 3.3, Aufgaben 8 bis 11: Moore- und Mealy-Automat', pdf='24', quelle=AS, themen=['t1'],
             details='Eine Musterlösung zu diesen Aufgaben liegt mir nicht vor.'),
          au('a5', 'altklausur', 'WS 24/25 W, Aufgabe 5: FSM', 'bonus', pdf=9, loesung=True, quelle='dt2425_exam_wdh.pdf', themen=['t1']),
          au('a6', 'aufgabenskript', 'Tutorteil 3.3, Aufgaben 5 bis 7: Zustandsdiagramm', 'bonus', pdf='45', quelle=AS, themen=['t1', 't2']),
          au('a7', 'aufgabenskript', 'Zentralübungsteil 4.1 Speicher', 'bonus', pdf='26–28', quelle=AS, themen=['t4']),
          au('a8', 'altklausur', 'WS 12/13 W, Aufgabe 6: Speicher', 'bonus', pdf=10, loesung=True, quelle='dt1213_exam_wdh.pdf', themen=['t4']),
      ], karten='Lernset Digitaltechnik, Kapitel 4.3 und 5', ablauf=ABLAUF + ' Skriptseiten aus dem Skript-Text (Teil II), die PDF-Seite ist jeweils 10 höher. An diesem Tag gibt es nur diesen einen Block.')

# ---------------------------------------------------------------- 31.12. (29. und 30.12. ausgefallen)
block('2026-12-31', 1, 'schaltungstheorie', 'Altklausur Schaltungstheorie WS 20/21',
      'Zwei Aufgaben, die mit dem Stoff bis zu den Zweitoren gehen. Der Rest von Aufgabe 2 braucht Eintore, Dualität und Linearisierung und kommt danach.', [], [
          au('a1', 'altklausur', 'WS 20/21, Aufgabe 1: Kirchhoff’sche Gesetze (10 Punkte)', pdf='2–3', loesung=True,
             details='Knoten, Zweige, Netzwerkgraph, KCL in Nullraumdarstellung mit dem Baumkonzept, Maschenmatrix. Für d den Hinweis beachten: Baumkanten mit der niedrigsten Nummer.'),
          au('a2', 'altklausur', 'WS 20/21, Aufgabe 2 a bis i: Zweitore (17 von 29 Punkten)', pdf='4–6', loesung=True,
             details='Widerstandsmatrix, Reziprozität, Grenzfall β → ∞, Kettenmatrix, implizite Beschreibung. Wiederholt den Block Zweitore vom 28.12.'),
          au('a3', 'altklausur', 'WS 20/21, Aufgabe 2 j bis n (12 Punkte)', 'bonus', pdf='6–8', loesung=True,
             details='Erst nach den passenden Blöcken: j (duales Zweitor) sowie k bis m (Quelleneintor, Zweipolersatzschaltung) nach Eintore und Dualität am 12.1., n (Linearisierung im Arbeitspunkt) nach dem Block am 1.1.'),
      ])

# ---------------------------------------------------------------- Plan
SAETZE = {
    '2026-12-26': 'Der erste Lerntag: Operatoren (Kap. 7) und der Mikrocontroller. Zwei Blöcke, je zwei Stunden.',
    '2026-12-28': 'Gestern ist ausgefallen, der Plan ist um einen Tag geschoben: heute Zweitore und Zahlen.',
    '2026-12-31': 'Der 29. und 30.12. sind ausgefallen. Heute zwei Aufgaben aus der Altklausur WS 20/21, die Blöcke ab dem 29.12. sind um drei Lerntage geschoben.',
    '2027-01-01': 'Neujahr: Induktion und Linearisierung. Die Abfrage holt den 28.12. zurück.',
    '2027-01-02': 'Programmieren und Lineare Algebra.',
    '2027-01-03': 'Operationsverstärker und Folgen.',
    '2027-01-04': 'Zweimal Programmieren.',
    '2027-01-05': 'MMIX und Netzwerkgraph.',
    '2027-01-06': 'Analysis und Lineare Algebra.',
    '2027-01-07': 'Analyseverfahren und das erste Mal Digitaltechnik.',
    '2027-01-08': 'Datentypen und Differentialrechnung.',
    '2027-01-09': 'Abbildungen und MOSFET. Morgen ist frei.',
    '2027-01-11': 'Kapitel 7.10 und Pipelining. Beide stehen in deinem Plan für diese Woche.',
    '2027-01-12': 'Ersatzschaltungen, Dualität und Cache.',
    '2027-01-13': 'Kontrollstrukturen und Arrays.',
    '2027-01-14': 'Ein Block: Zeichenketten und Strukturen. Bis zum 18.1. gibt es danach keine festen Blöcke.',
    '2027-01-18': 'Reaktanzen und Schaltnetze.',
    '2027-01-19': 'Wechselstromrechnung und Timing.',
    '2027-01-20': 'Nur ein Block: Zustandsautomaten. Bis zur Probeklausur am 31.1. gibt es danach keine festen Blöcke.',
}
FREI = ['2026-12-24', '2026-12-27', '2027-01-10', '2027-01-17', '2027-01-24', '2027-01-30', '2027-02-07', '2027-02-10', '2027-02-19']  # höchstens ein Ruhetag pro Woche
KLAUSUREN = [
    ('2027-02-09', ['computertechnik', 'programmieren'], 'Klausur Computertechnik und Programmieren'),
    ('2027-02-15', ['analysis'], 'Klausur Analysis 1'),
    ('2027-02-18', ['schaltungstheorie'], 'Klausur Schaltungstheorie'),
    ('2027-02-23', ['linalg'], 'Klausur Lineare Algebra'),
    ('2027-02-25', ['digitaltechnik'], 'Klausur Digitaltechnik'),
]
PROBEN = [
    ('2027-01-31', ['schaltungstheorie'], 'Probeklausur Schaltungstheorie WS 25/26'),
    # Annahme: Die Probeklausur WS 24/25 liegt am 16.2., der 17.2. bleibt für Fehlerliste und CheatSheet
    ('2027-02-16', ['schaltungstheorie'], 'Probeklausur Schaltungstheorie WS 24/25'),
]
ZEITRAEUME = [
    {'von': '2027-01-07', 'bis': '2027-01-17', 'frei': ['2027-01-10', '2027-01-17'], 'schwerpunkte': [
        {'fach': 'schaltungstheorie', 'text': 'Kapitel 7.10 (Aufgaben WS 24/25 W A1, WS 23/24 W A1 e–h), Ersatzschaltungen, Dualität'},
        {'fach': 'computertechnik', 'text': 'Pipelining, Cache'}]},
    {'von': '2027-01-18', 'bis': '2027-01-31', 'frei': ['2027-01-24', '2027-01-30'], 'schwerpunkte': [
        {'fach': 'schaltungstheorie', 'text': 'Reaktanzen, Wechselstromrechnung. 31.1. Probeklausur WS 25/26'},
        {'fach': 'digitaltechnik', 'text': 'Schaltnetze, Schaltwerke, Speicher'}]},
    {'von': '2027-02-01', 'bis': '2027-02-08', 'frei': ['2027-02-07'], 'schwerpunkte': [
        {'fach': 'computertechnik', 'text': 'Computertechnik und Programmieren'},
        {'fach': 'digitaltechnik', 'text': 'kurz Digitaltechnik'}]},
    {'von': '2027-02-10', 'bis': '2027-02-14', 'frei': ['2027-02-10'], 'schwerpunkte': [{'fach': 'analysis', 'text': 'Analysis 1'}]},
    {'von': '2027-02-16', 'bis': '2027-02-17', 'schwerpunkte': [{'fach': 'schaltungstheorie', 'text': 'Probeklausur WS 24/25, Fehlerliste, CheatSheet'}]},
    {'von': '2027-02-19', 'bis': '2027-02-22', 'frei': ['2027-02-19'], 'schwerpunkte': [
        {'fach': 'linalg', 'text': 'Lineare Algebra'}, {'fach': 'digitaltechnik', 'text': 'etwas Digitaltechnik'}]},
    {'von': '2027-02-24', 'bis': '2027-02-24', 'schwerpunkte': [{'fach': 'digitaltechnik', 'text': 'Digitaltechnik'}]},
]


KK = os.path.join(ROOT, '..', 'karteikarten')
with open(os.path.join(ROOT, 'tools', 'karten.json'), encoding='utf-8') as _f:
    KARTEN = json.load(_f)


def load_inhalt(bid):
    path = os.path.join(ROOT, 'tools', 'inhalte', 'b_' + bid.replace('-', '_') + '.py')
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location('inhalt', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SONDERTAGE = {'2026-12-23', '2026-12-25', '2026-12-31'}


def main():
    tage = {}
    for b in B:
        tage.setdefault(b['datum'], {'datum': b['datum'], 'bloecke': []})['bloecke'].append(b['id'])
    for t in tage.values():
        t['bloecke'].sort(key=lambda bid: int(bid.rsplit('-', 1)[1]))
    for d, s in SAETZE.items():
        tage[d]['satz'] = s
    tage['2026-12-23']['satz'] = 'Der Start: die erste Altklausur.'
    tage['2026-12-25']['satz'] = 'Zweite Altklausur, nur mit dem Stoff bis Kapitel 7.9.'
    for d in FREI:
        tage[d] = {'datum': d, 'art': 'frei'}
    for d, f, t in KLAUSUREN:
        tage[d] = {'datum': d, 'art': 'klausur', 'faecher': f, 'titel': t}
    for d, f, t in PROBEN:
        tage[d] = {'datum': d, 'art': 'probe', 'faecher': f, 'titel': t}
    tage = sorted(tage.values(), key=lambda t: t['datum'])

    # „Gestern“ = letzter Tag mit Blöcken davor. Altklausur-Tage zählen nicht (Sondertage ohne Abfrage).
    learn = [t for t in tage if t.get('bloecke') and t['datum'] not in SONDERTAGE]
    byid = {b['id']: b for b in B}
    for i, t in enumerate(learn):
        if i == 0:
            continue
        prev = learn[i - 1]
        for bid in t['bloecke']:
            b = byid[bid]
            src = f"{prev['datum']}-{b['block']}"
            b['abfrageVon'] = src if src in byid else None

    os.makedirs(os.path.join(OUT, 'bloecke'), exist_ok=True)
    problems = []
    for b in B:
        m = load_inhalt(b['id'])
        if m:
            extra = getattr(m, 'THEMEN_EXTRA', {})
            for t in b['themen']:
                t.update(extra.get(t['id'], {}))
            b['folien'] = getattr(m, 'FOLIEN', [])
            b['fragen'] = getattr(m, 'FRAGEN', [])
            for k in ('zfLinks',):
                if hasattr(m, k.upper()):
                    b[k] = getattr(m, k.upper())
        # PDF-Zusammenfassung je Thema (tools/build_pdf.js -> data/zf/<block>/<thema>.pdf)
        for t in b['themen']:
            pf = os.path.join(OUT, 'zf', b['id'], t['id'] + '.pdf')
            if os.path.exists(pf):
                t['pdf'] = 'data/zf/%s/%s.pdf' % (b['id'], t['id'])
        # Lösungs- und Hinweis-PDF je Aufgabe (tools/build_pdf.js -> data/loes/<block>/<aufgabe>[-hinweise].pdf)
        for a in b['aufgaben']:
            for key, suf in (('loesungPdf', ''), ('hinweisPdf', '-hinweise')):
                pf = os.path.join(OUT, 'loes', b['id'], a['id'] + suf + '.pdf')
                if os.path.exists(pf):
                    a[key] = 'data/loes/%s/%s%s.pdf' % (b['id'], a['id'], suf)
        # Karten-Verweise (deck, term) in {term, def} auflösen
        for t in b['themen']:
            if t.get('karten'):
                res = []
                for deck, term in t['karten']:
                    hits = [c for c in KARTEN.get(deck, []) if c['term'] == term]
                    if not hits:
                        problems.append(f"{b['id']} {t['id']}: Karte nicht gefunden: {deck} / {term}"); continue
                    c = next((h for h in hits if not h.get('img')), hits[0])
                    k = {'term': c['term'], 'def': c.get('def', '')}
                    if c.get('img'): k['img'] = c['img']
                    res.append(k)
                t['karten'] = res
        # Prüfungen
        tids = {t['id'] for t in b['themen']}
        seen = set()
        for q in b.get('fragen', []):
            if q['id'] in seen: problems.append(f"{b['id']}: doppelte Frage-ID {q['id']}")
            seen.add(q['id'])
            if q['thema'] not in tids: problems.append(f"{b['id']} {q['id']}: unbekanntes Thema {q['thema']}")
            if q['typ'] == 'auswahl' and not (0 <= q['richtig'] < len(q['optionen'])): problems.append(f"{b['id']} {q['id']}: richtig außerhalb")
            if q['typ'] not in ('auswahl', 'wahrfalsch', 'zahl', 'reihenfolge'): problems.append(f"{b['id']} {q['id']}: Typ {q['typ']}")
            if q['typ'] == 'wahrfalsch' and not isinstance(q['richtig'], bool): problems.append(f"{b['id']} {q['id']}: wahrfalsch braucht bool")
            if q['typ'] == 'zahl' and not isinstance(q['richtig'], (int, float)): problems.append(f"{b['id']} {q['id']}: zahl braucht Zahl")
            if q['typ'] == 'reihenfolge' and len(q.get('schritte', [])) < 3: problems.append(f"{b['id']} {q['id']}: zu wenige Schritte")
            if not q.get('erklaerung'): problems.append(f"{b['id']} {q['id']}: keine Erklärung")
        if b.get('fragen') and len(b['fragen']) < 12: problems.append(f"{b['id']}: nur {len(b['fragen'])} Fragen")
        # Bilder: aus dem Karteikarten-Repo kopieren, wenn sie fehlen
        blob = json.dumps(b, ensure_ascii=False)
        for img in sorted(set(re.findall(r'schaltbilder/[\w.-]+\.svg', blob))):
            dst = os.path.join(ROOT, img)
            if not os.path.exists(dst):
                src = os.path.join(KK, img)
                if os.path.exists(src):
                    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(src, dst)
                else:
                    problems.append(f"{b['id']}: Bild fehlt: {img}")
        with open(os.path.join(OUT, 'bloecke', b['id'] + '.json'), 'w', encoding='utf-8') as f:
            json.dump(b, f, ensure_ascii=False, indent=1)

    plan = {
        'version': 1, 'start': '2026-12-23', 'ende': '2027-02-25',
        'faecher': FAECHER, 'tage': tage, 'zeitraeume': ZEITRAEUME,
        'zusammenfassungen': [{'id': i, 'fach': f, 'titel': t, 'dir': d, 'seiten': n, 'breite': 1241, 'hoehe': 1754} for i, f, t, d, n in ZF],
    }
    with open(os.path.join(OUT, 'plan.json'), 'w', encoding='utf-8') as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    # Prognose
    import importlib
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    pg = importlib.import_module('prognose')
    faecher = []
    lap = lambda k, n: round((k + 1) / (n + 2) * 100)
    for F in [pg.CT, pg.ST, pg.DT]:
        n = len(F['klausuren'])
        fe = F.get('fenster')
        auf = []
        for a in F['aufgaben']:
            if len(a['punkte']) != n: problems.append(f"Prognose: {a['titel']} – {len(a['punkte'])} Punktwerte statt {n}")
            bl = a['block'] if isinstance(a.get('block'), list) else ([a['block']] if a.get('block') else [])
            for b in bl:
                if b not in byid: problems.append(f"Prognose: Block {b} unbekannt")
            typen = []
            for t in a['typen']:
                if not set(t['in']) <= set(range(1, n + 1)): problems.append(f"Prognose: {t['text']} – Klausurnummer außerhalb")
                k = len(t['in'])
                x = dict(t, k=k, p=lap(k, n))
                if fe:
                    nf = n - fe['ab'] + 1; kf = sum(1 for i in t['in'] if i >= fe['ab'])
                    x.update(kf=kf, nf=nf, pf=lap(kf, nf))
                typen.append(x)
            typen.sort(key=lambda t: -t['k'])
            auf.append(dict(a, block=bl or None, typen=typen, schnitt=round(sum(a['punkte']) / n, 1), anteil=None))
        summe = [sum(a['punkte'][i] for a in F['aufgaben']) for i in range(n)]
        for a in auf:
            a['anteil'] = round(sum(a['punkte']) / sum(summe) * 100)
        auf.sort(key=lambda a: -a['schnitt'])
        e = {'fach': F['fach'], 'quelle': F['quelle'], 'hinweis': F['hinweis'], 'klausuren': F['klausuren'], 'n': n, 'gesamt': summe, 'aufgaben': auf}
        if fe: e['fenster'] = fe['text']
        if F.get('langzeit'):
            L = F['langzeit']; N = L['n']; nn = N - L['neu'] + 1
            th = []
            for t in L['themen']:
                if not set(t['in']) <= set(range(1, N + 1)): problems.append(f"Prognose: {t['text']} – Klausurnummer außerhalb")
                k = len(t['in']); kn = sum(1 for i in t['in'] if i >= L['neu'])
                th.append(dict(text=t['text'], k=k, p=lap(k, N), kn=kn, nn=nn))
            th.sort(key=lambda t: -t['k'])
            e['langzeit'] = {'text': L['text'], 'n': N, 'themen': th}
        faecher.append(e)
    with open(os.path.join(OUT, 'prognose.json'), 'w', encoding='utf-8') as f:
        json.dump({'methode': pg.METHODE, 'faecher': faecher, 'fehlt': pg.FEHLT}, f, ensure_ascii=False, indent=1)
    n = sum(1 for b in B if b['datum'] not in SONDERTAGE)
    print(f'{len(B)} Einträge ({n} Lernblöcke), {sum(len(b.get("fragen", [])) for b in B)} Fragen')
    if problems:
        print('PROBLEME:'); print('\n'.join(problems)); sys.exit(1)


if __name__ == '__main__':
    main()
