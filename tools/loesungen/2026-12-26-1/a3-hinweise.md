Hinweise zu den Programmieraufgaben 07.04 k–m (Skript S. 231–233). Keine fertige Lösung, nur Denkanstöße.

## 07.04 k) Bits setzen, löschen, ändern

- Baue für jede Bitnummer $n$ eine Maske mit `1 << n`.
- Setzen: Welcher Operator macht aus 0 sicher 1 und lässt 1 stehen?
- Löschen: Maske **invertieren** (`~`) und mit welchem Operator verknüpfen?
- Ändern (umkippen): Welcher Operator dreht ein Bit genau dann um, wenn in der Maske eine 1 steht?
- Test: Eingabe 0 muss `0x900c` liefern.

## 07.04 l) 64 Bit aus zwei 32-Bit-Hälften

- `a` muss um 32 Stellen nach links. Aber `a` ist nur 32 Bit breit. Was passiert beim Schieben um die volle Breite?
- Vorher in einen 64-Bit-Typ umwandeln (Cast).
- Die beiden Hälften überlappen nicht: Mit welchem bitweisen Operator fügt man sie zusammen?

## 07.04 m) Halbbytes vertauschen

- Unteres Halbbyte nach oben: `<< 4`. Oberes nach unten: `>> 4`.
- Beide Teile wieder zusammenfügen.
- Es gibt eine Hilfsvariable `b`. Wozu könnte sie dienen?
