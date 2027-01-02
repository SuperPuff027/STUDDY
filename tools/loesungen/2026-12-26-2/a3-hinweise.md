Hinweise zu den Mikrocontroller-Aufgaben 05_reset_int und 06_taster_int1 (Skript S. 41–49). Keine fertige Lösung, nur Denkanstöße.

## 05_reset_int: Interrupt-Vektor-Tabelle

- Jeder Eintrag belegt 4 Byte. Die Bytes sind als 16-Bit-Wörter in Little Endian zu lesen.
- `0c 94` ergibt den Opcode, die nächsten zwei Bytes das Sprungziel als **Wortadresse**. Umrechnung in eine Byte-Adresse?
- Wohin springen alle nicht benutzten Vektoren, und was passiert dort?
- Verfolge den Weg ab Adresse 0: Startup-Code, `main`, `_exit`.

## 06_taster_int1

- Vier Register: `DDRD`, `SREG` (I-Bit), `EIMSK` (INT1), `EICRA` (ISC11, ISC10).
- Fallende Flanke: welche Bitkombination aus der Tabelle auf S. 46?
- In der ISR nur das Nötigste: LED umschalten.
- Danach muss `main` in einer Endlosschleife warten.
