Hinweise zu den Programmieraufgaben 10.01 a–b und 10.02 a–b (Skript S. 308–312). Keine fertige Lösung, nur Denkanstöße.

## 10.01 a) Strukturdefinition

- `typedef struct Song { … } Song;` Dann reicht `Song s;`.
- 32-Bit-Festkommazahl: `int` (auf den üblichen Systemen 32 Bit) oder ganz genau `int32_t` aus `<stdint.h>`.

## 10.01 b) Einlesen und ausgeben

- Zugriff mit dem Punkt-Operator: `s.name`, `s.duration`.
- `s.name` ist schon eine Adresse: kein `&` bei `scanf`. Bei `s.duration` schon.
- Minuten: ganzzahlige Division durch 60. Sekunden: Rest `% 60`.
- Zwei Stellen mit führender Null: `%02d`.
- Test: 123 → `02:03`.

## 10.02 a) Null-Initialisierung prüfen

- Adresse der Struktur in `unsigned char *` umwandeln und `sizeof(person)` Bytes ausgeben (wie 09.03 c).
- Das Format verlangt `0x00`.

## 10.02 b) Initialisierer mit Werten

- Welche Bytes werden jetzt belegt? Wie viele Zeichen hat `"Max Mustermann"` plus Null?
- Wo steht 15 als `int` im Speicher (Offset, Byte-Reihenfolge)?
- Was steht in den restlichen Bytes von `name`?
