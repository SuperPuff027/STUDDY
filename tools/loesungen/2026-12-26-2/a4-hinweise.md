Hinweise zu den Mikrocontroller-Aufgaben 07_drehgeber_taster_int0_int1 bis 10_drehgeber_LED_Frequenz (Skript S. 50–62). Keine fertige Lösung, nur Denkanstöße.

## 07: Drehrichtung erkennen

- A hängt an PD2/INT0, B an PD1.
- Schau dir die Diagramme auf S. 51 an: Welchen Pegel hat PD1 im Moment der **steigenden** Flanke an PD2, links und rechts?
- INT0 also auf steigende Flanke stellen (ISC01, ISC00) und in der ISR `PIND` abfragen.
- INT1 (Taster) bleibt wie in 06 erhalten.

## 08: Timer 1 mit Prescaler 1024

- Vier Schritte: PD0 Ausgang, I-Bit, `TOIE1` in `TIMSK1`, `CS12` und `CS10` in `TCCR1B`.
- Zeit bis zum Überlauf: Ein 16-Bit-Timer zählt 65536 Schritte. Wie lange dauert ein Schritt bei 20 MHz / 1024?
- Die Periode der LED besteht aus zwei Überläufen (an und aus).

## 09: Jede Sekunde ein Interrupt

- Wie viele Timer-Takte sind 1 s? Der Timer soll nicht bei 0 starten, sondern so, dass bis 65536 genau diese Anzahl fehlt.
- Den Startwert in `main` **und** in der ISR setzen, sonst läuft der Timer ab dem zweiten Mal wieder ab 0.

## 10: Blinkfrequenz über den Drehgeber

- a) Wie b) in 09, nur mit einem 8-Bit-Timer (Überlauf bei 256) und 1/100 s.
- b) 5 Hz Blinkfrequenz: Wie lange ist die LED an, wie lange aus? Wie viele 10-ms-Überläufe sind das?
- Alle globalen Variablen, die in einer ISR geändert werden, brauchen `volatile`.
- f) Erst den Anpassungswert aus der Tabelle holen, dann prüfen, ob die Grenze 1 bzw. 100 überschritten würde.
