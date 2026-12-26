# Computertechnik: Mikrocontroller Ports, Interrupts, Timer (26.12., Block 2)
# Fakten aus dem Skript „Mikrocontroller-Programmierung“ Kap. 1–3. Keine Frage löst eine Skript-Aufgabe
# (andere Pins und Register als dort, kein Startwert für 1 s, kein Prescaler 1024).

FOLIEN = [
    {'titel': 'Der ATmega1284p', 'teile': [
        {'liste': ['8 Bit Wortbreite, Zweiadress-Maschine', 'getaktet mit 20 MHz, programmiert über JTAG', 'vier Ports A, B, C, D mit je 8 Pins', 'kein Betriebssystem: das Programm läuft „bare metal“']},
    ]},
    {'titel': 'Drei Register pro Port', 'teile': [
        {'liste': ['**DDRn:** Richtung. Bit = 1 heißt Ausgang, Bit = 0 Eingang', '**PORTn:** bei Ausgang der Pegel, bei Eingang der Pull-Up (1 = an)', '**PINn:** den Pegel am Pin lesen']},
        {'text': 'Ein Eingang ohne Pull-Up und ohne äußere Beschaltung liegt auf unbestimmtem Potential.'},
    ]},
    {'titel': 'Nur ein Bit ändern', 'teile': [
        {'liste': ['Ausgang: `DDRB |= (1 << 2);`', 'High: `PORTB |= (1 << 2);`', 'Low: `PORTB &= ~(1 << 2);`', 'lesen: `if (PINB & (1 << 2))`']},
        {'text': 'Immer mit Masken arbeiten. Eine Zuweisung wie `DDRB = …` ändert alle 8 Pins.'},
    ]},
    {'titel': 'Polling oder Interrupt', 'teile': [
        {'text': '**Polling:** Die Hauptschleife fragt das PIN-Register immer wieder ab.'},
        {'text': '**Interrupt:** Ein Ereignis unterbricht das Programm, der Prozessor springt über die Interrupt-Vektor-Tabelle in die ISR und danach zurück.'},
        {'big': 'Taster prellen: Ein Druck kann mehrere Flanken erzeugen.'},
    ]},
    {'titel': 'Wann springt der Prozessor?', 'teile': [
        {'formel': r'\text{I in SREG} \;\wedge\; \text{INTn in EIMSK} \;\wedge\; \text{INTFn in EIFR}'},
        {'text': 'I-Bit: Interrupts global frei. INTn: externer Interrupt n frei. INTFn: das Ereignis ist eingetreten.'},
        {'text': 'EICRA legt das Ereignis mit ISCn1, ISCn0 fest: 00 Low-Pegel, 01 Pegeländerung, 10 fallende, 11 steigende Flanke.'},
    ]},
    {'titel': 'Timer zählen im Hintergrund', 'teile': [
        {'text': 'T0 und T2 haben 8 Bit, T1 und T3 haben 16 Bit. Beim Überlauf kann ein Interrupt kommen (TOIE in TIMSKn).'},
        {'formel': r'T_\text{Überlauf} = \frac{2^{n} \cdot N}{f_\text{clk}}'},
        {'text': '$n$: Bitbreite des Timers, $N$: Teiler (Prescaler) aus TCCRnB, $f_\\text{clk} = 20\\,\\text{MHz}$. Ein Startwert in TCNTn verkürzt die Zeit.'},
    ]},
    {'typ': 'falle', 'titel': 'Der Compiler streicht deine Warteschleife', 'teile': [
        {'big': 'Eine leere Schleife tut für den Compiler nichts.'},
        {'text': 'Bei Optimierung entfernt er sie samt Zählvariable. Mit `volatile` muss er jeden Zugriff wirklich ausführen.'},
    ]},
]

THEMEN_EXTRA = {
    't1': {'zusammenfassung': '''- ATmega1284p im 40-Pin-DIP-Gehäuse, 8 Bit, 20 MHz, Programmierung über JTAG
- Ports A bis D mit je 8 Pins; viele Pins haben Zusatzfunktionen (INT0, ADC, PWM-Ausgänge)
- Kein Betriebssystem: Speicherlayout und Interrupt-Vektoren kommen direkt aus dem Datenblatt'''},
    't2': {'zusammenfassung': '''- DDRn Bit $i$ = 1: Pin $i$ ist Ausgang, = 0: Eingang
- PORTn: bei Ausgang der Pegel (1 = High), bei Eingang der Pull-Up (1 = an)
- PINn: aktuellen Pegel lesen
- Einzelne Bits immer mit `|=`, `&= ~` und `&` ändern bzw. prüfen'''},
    't3': {'zusammenfassung': '''- Compiler und Linker getrennt: erst Objektdateien, dann das ausführbare Programm
- Wortbreiten auf dem 8-Bit-Prozessor sind kleiner als am PC; mit `sizeof` nachprüfen
- `volatile` verbietet dem Compiler, Zugriffe wegzuoptimieren'''},
    't4': {'zusammenfassung': '''- Taster prellen im Mikro- bis Millisekundenbereich
- Entprellen in Hardware (RC-Glied) oder in Software
- Polling: Hauptschleife liest das PIN-Register immer wieder'''},
    't5': {'zusammenfassung': '''- SREG Bit 7 (I): Interrupts global frei
- EIMSK: INT0 bis INT2 einzeln freischalten
- EICRA: je zwei Bits ISCn1, ISCn0: 00 Low, 01 Änderung, 10 fallend, 11 steigend
- EIFR: Flags INTFn zeigen das Ereignis an
- Die ISR wird mit `ISR(INTn_vect)` geschrieben'''},
    't6': {'zusammenfassung': '''- T0, T2: 8 Bit; T1, T3: 16 Bit
- TCCRnB, Bits CSn2 bis CSn0: Taktquelle und Prescaler
- TIMSKn, Bit TOIE: Überlauf-Interrupt frei
- TCNTn: aktueller Zählwert, auch als Startwert
- Überlaufzeit $T = 2^n N / f_\\text{clk}$'''},
}

FRAGEN = [
    {'id': 'g1', 'thema': 't1', 'typ': 'auswahl', 'frage': 'Welche Wortbreite hat der ATmega1284p im Praktikum?',
     'optionen': ['8 Bit', '16 Bit', '32 Bit', '64 Bit'], 'richtig': 0,
     'erklaerung': 'Laut Skript Kap. 1.1: Die Wortbreite beträgt 8 Bit.'},
    {'id': 'g2', 'thema': 't1', 'typ': 'zahl', 'frage': 'Mit wie vielen MHz wird der Mikrocontroller im Praktikum getaktet?', 'richtig': 20, 'toleranz': 0,
     'erklaerung': 'Skript Kap. 1.1: 20 MHz.'},
    {'id': 'g3', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Welcher Wert in welchem Register macht Pin $i$ von Port n zum Ausgang?',
     'optionen': ['Bit $i$ in DDRn = 1', 'Bit $i$ in DDRn = 0', 'Bit $i$ in PORTn = 1', 'Bit $i$ in PINn = 1'], 'richtig': 0,
     'erklaerung': 'DDRn ist das Data Direction Register. Gesetztes Bit heißt Ausgang.'},
    {'id': 'g4', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Ein Pin soll Eingang mit Pull-Up sein. Welche Einstellung?',
     'optionen': ['DDR-Bit 0, PORT-Bit 1', 'DDR-Bit 1, PORT-Bit 1', 'DDR-Bit 0, PORT-Bit 0', 'DDR-Bit 1, PORT-Bit 0'], 'richtig': 0,
     'erklaerung': 'Eingang heißt DDR-Bit 0. Bei einem Eingang schaltet das PORT-Bit den Pull-Up-Widerstand ein.'},
    {'id': 'g5', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Aus welchem Register liest du den Pegel, der gerade an einem Pin anliegt?',
     'optionen': ['PINn', 'PORTn', 'DDRn', 'SREG'], 'richtig': 0,
     'erklaerung': 'PINn ist das Pin-Register. PORTn enthält nur den Wert, den du selbst geschrieben hast.'},
    {'id': 'g6', 'thema': 't2', 'typ': 'auswahl', 'frage': 'PB2 soll Ausgang werden, alle anderen Pins von Port B sollen bleiben, wie sie sind. Welcher Code?',
     'optionen': ['`DDRB |= (1 << 2);`', '`DDRB = (1 << 2);`', '`DDRB &= (1 << 2);`', '`PORTB |= (1 << 2);`'], 'richtig': 0,
     'erklaerung': 'ODER mit der Maske setzt nur Bit 2. `=` und `&=` verändern auch die anderen Bits, PORTB legt keine Richtung fest.'},
    {'id': 'g7', 'thema': 't2', 'typ': 'auswahl', 'frage': 'Wie löschst du Bit 6 in PORTC, ohne die anderen Bits zu ändern?',
     'optionen': ['`PORTC &= ~(1 << 6);`', '`PORTC |= ~(1 << 6);`', '`PORTC ^= (1 << 6);`', '`PORTC &= (1 << 6);`'], 'richtig': 0,
     'erklaerung': 'UND mit einer Maske, die überall 1 ist außer an Stelle 6. `^=` würde das Bit umschalten, nicht sicher löschen.'},
    {'id': 'g8', 'thema': 't3', 'typ': 'wahrfalsch', 'frage': 'Eine leere Warteschleife `for (i = 0; i < 20000; i++) {}` darf der Compiler bei Optimierung entfernen, wenn `i` nicht `volatile` ist.', 'richtig': True,
     'erklaerung': 'Aus Sicht des Compilers passiert in der Schleife nichts (Skript Kap. 2.5). Mit `volatile` muss er jeden Zugriff ausführen.'},
    {'id': 'g9', 'thema': 't4', 'typ': 'auswahl', 'frage': 'Was heißt „Polling“?',
     'optionen': ['Die Hauptschleife fragt den Pegel immer wieder ab', 'Der Pin löst bei einer Flanke eine ISR aus', 'Ein Timer zählt im Hintergrund', 'Der Pull-Up zieht den Pin auf High'], 'richtig': 0,
     'erklaerung': 'Beim Polling wartet das Programm aktiv. Beim Interrupt meldet sich die Hardware von selbst.'},
    {'id': 'g10', 'thema': 't4', 'typ': 'wahrfalsch', 'frage': 'Ein einziger Tastendruck kann mehrere Flanken am Pin erzeugen.', 'richtig': True,
     'erklaerung': 'Die Kontakte prellen und wechseln im Mikro- bis Millisekundenbereich hin und her. Deshalb muss man entprellen.'},
    {'id': 'g11', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Wo werden Interrupts global freigeschaltet?',
     'optionen': ['I-Bit im Register SREG', 'Bit INT0 in EIMSK', 'Register EICRA', 'Register EIFR'], 'richtig': 0,
     'erklaerung': 'Bit 7 von SREG ist das I-Bit. EIMSK schaltet nur einzelne externe Interrupts frei.'},
    {'id': 'g12', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Welche Bits ISCn1, ISCn0 in EICRA lösen den externen Interrupt bei einer steigenden Flanke aus?',
     'optionen': ['11', '10', '01', '00'], 'richtig': 0,
     'erklaerung': '00 Low-Pegel, 01 jede Pegeländerung, 10 fallende Flanke, 11 steigende Flanke.'},
    {'id': 'g13', 'thema': 't5', 'typ': 'auswahl', 'frage': 'Welches Register zeigt mit INTFn an, dass das Ereignis eines externen Interrupts eingetreten ist?',
     'optionen': ['EIFR', 'EIMSK', 'EICRA', 'TIMSK0'], 'richtig': 0,
     'erklaerung': 'EIFR ist das External Interrupt Flag Register.'},
    {'id': 'g14', 'thema': 't5', 'typ': 'reihenfolge', 'frage': 'Bring den Ablauf eines externen Interrupts in die richtige Reihenfolge.',
     'schritte': ['Die Flanke tritt am Pin auf', 'INTFn in EIFR wird gesetzt', 'INTFn, INTn und I-Bit sind alle 1', 'Sprung über die Interrupt-Vektor-Tabelle in die ISR', 'Rückkehr ins unterbrochene Programm'],
     'erklaerung': 'Das Flag allein reicht nicht: Erst die UND-Verknüpfung mit INTn aus EIMSK und dem I-Bit aus SREG führt zum Sprung.'},
    {'id': 'g15', 'thema': 't6', 'typ': 'zahl', 'frage': 'Timer 0 (8 Bit) läuft mit $f_\\text{clk}/256$ bei 20 MHz ab 0. Nach wie vielen Millisekunden läuft er über?', 'richtig': 3.2768, 'toleranz': 0.01,
     'erklaerung': '$T = 2^8 \\cdot 256 / 20\\,\\text{MHz} = 65\\,536 / 20 \\cdot 10^6\\,\\text{s} = 3{,}2768\\,\\text{ms}$.'},
    {'id': 'g16', 'thema': 't6', 'typ': 'auswahl', 'frage': 'Welche Timer des ATmega1284p sind 16-Bit-Timer?',
     'optionen': ['T1 und T3', 'T0 und T2', 'T0 und T1', 'alle vier'], 'richtig': 0,
     'erklaerung': 'T0 und T2 haben 8 Bit, T1 und T3 haben 16 Bit.'},
    {'id': 'g17', 'thema': 't6', 'typ': 'auswahl', 'frage': 'Welchen Takt bekommt Timer 1, wenn CS12, CS11, CS10 in TCCR1B auf 010 stehen?',
     'optionen': ['$f_\\text{clk}/8$', '$f_\\text{clk}/64$', '$f_\\text{clk}$', 'Timer gestoppt'], 'richtig': 0,
     'erklaerung': 'Laut Tabelle in Kap. 3.6: 000 gestoppt, 001 clk, 010 clk/8, 011 clk/64.'},
    {'id': 'g18', 'thema': 't6', 'typ': 'auswahl', 'frage': 'Welches Bit schaltet den Überlauf-Interrupt eines Timers frei?',
     'optionen': ['TOIE in TIMSKn', 'INT0 in EIMSK', 'I in SREG', 'CSn0 in TCCRnB'], 'richtig': 0,
     'erklaerung': 'TOIE (Timer Overflow Interrupt Enable) ist Bit 0 in TIMSKn. Zusätzlich muss das I-Bit gesetzt sein.'},
]
