Hinweise zu den Mikrocontroller-Aufgaben 01_led und 02_datentypen (Skript S. 20–32). Keine fertige Lösung, nur Denkanstöße.

## 01_led: LED zum Leuchten bringen

- An welchem Pin hängt die LED? Im Schaltplan zum Grundaufbau nachsehen (Port D, ein Bit).
- Zwei Register sind nötig: eines für die **Richtung** (Eingang/Ausgang), eines für den **Pegel**.
- Was passiert, wenn `main` zurückkehrt? Sieh dir im Skript an, wohin `_exit` springt.
- b) Was bewirkt `PORTD = 0`?

## 02_datentypen: Wortbreite ermitteln

- Auf dem Mikrocontroller gibt es kein `printf` und keinen Bildschirm. Die LED ist die einzige Ausgabe.
- Also: LED nur einschalten, wenn eine Bedingung wie `sizeof(int) == …` stimmt.
- Nacheinander für `char`, `short`, `int`, `long`, `long long`, `float`, `double` ausprobieren.
- Tipp: Die Ergebnisse unterscheiden sich vom PC. Der ATmega1284P ist ein 8-Bit-Prozessor.
