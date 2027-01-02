Hinweise zu den Mikrocontroller-Aufgaben 03_led_blinken_schleife und 04_taster_pollen (Skript S. 33–40). Keine fertige Lösung, nur Denkanstöße.

## 03 a)–c): Blinken mit Warteschleife

- Aufbau: Endlosschleife, darin eine leere `for`-Schleife, danach LED umschalten (`^=`).
- Blinkt die LED nicht? Überlege, was der Optimierer mit einer Schleife macht, in der nichts passiert (S. 33).
- Vergleiche mit `make show` den Code mit und ohne `volatile`.

## 03 d)–g): Wertebereiche

- Wie groß ist `int` auf dem AVR (02_datentypen)? Was ist der größte Wert?
- Was passiert mit `i < MAX`, wenn `i` diesen Wert gar nicht erreichen kann?
- Dieselbe Frage für `unsigned int` und 65536.

## 03 h): Blinkfrequenz

- Wie viele 8-Bit-Register braucht ein `unsigned long` im Vergleich zu `unsigned int`?
- Was bedeutet das für die Anzahl der Befehle pro Schleifendurchlauf?

## 04_taster_pollen

- Der Taster hängt an PD3 und zieht den Pin beim Drücken auf **Masse** (Low).
- Einlesen über `PIND`, nicht über `PORTD`.
- „Permanentes Drücken soll nichts ändern“: Du brauchst den **vorherigen** Zustand. Umschalten nur beim Wechsel von nicht gedrückt auf gedrückt.
