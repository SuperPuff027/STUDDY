Hinweise zur Mikrocontroller-Aufgabe 11_drehgeber_servo (Skript S. 63–73). Keine fertige Lösung, nur Denkanstöße.

## Abschätzung 8 oder 16 Bit

- Wie viele Timer-Takte sind 20 ms bei 20 MHz und dem **größten** Prescaler (1024)? Passt das in 8 Bit (max. 255)?
- Für die Teiler 1, 8, 64, 256, 1024 ausrechnen, welcher noch in 16 Bit (max. 65535) passt und dabei die **feinste** Auflösung gibt.

## PWM-Modus und Register

- Gesucht ist ein Fast-PWM-Modus, bei dem TOP in einem Register steht, das **nicht** OCR1A ist (OCR1A brauchst du für die Pulsweite). Tabelle S. 66.
- Periode: Der Zähler läuft von 0 bis TOP, das sind TOP + 1 Takte.
- Pulsweite: Takte = Zeit · Timer-Frequenz.
- COM1A1/COM1A0: Der Ausgang soll bei 0 auf High gehen und beim Compare Match auf Low.

## Implementierung

- PD5 (OC1A) als Ausgang, sonst kommt das Signal nicht am Pin an.
- WGM-Bits sind auf **zwei** Register verteilt: WGM11, WGM10 in `TCCR1A`, WGM13, WGM12 in `TCCR1B`.
- ISR wie in 07: Pegel an PD1 bei steigender Flanke an PD2.
- Links = 2,5 ms = größerer OCR1A-Wert. Grenzen vor dem Addieren bzw. Subtrahieren prüfen.
- `DREHGEBER_DELTA` ausprobieren. Starte z. B. mit 100 Takten.
