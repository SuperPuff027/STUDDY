Hinweise zu den Programmieraufgaben 05.04 h–p (Skript S. 125–131). h, i, l, m, n und o sind Code-Beispiele zum Ausprobieren, j, k und p sind Moodle-Aufgaben.

## 05.04 h) und i) `_BitInt`

- Rechne `6 + 4` im 4-Bit-Zweierkomplement. Welcher Wertebereich gilt?
- `sizeof` liefert den eingebauten Typ, der die Bits aufnimmt, nicht die Bitzahl.

## 05.04 j) drei vorzeichenbehaftete 6-Bit-Zahlen

- Deklaration mit `_BitInt(…)`.
- 16 + 16 = 32 passt nicht in 6 Bit mit Vorzeichen. Welcher Wert ergibt sich aus `10 0000` im Zweierkomplement?
- `printf` kennt keinen Spezifizierer für `_BitInt`. Vor der Ausgabe in welchen Typ umwandeln?

## 05.04 k) drei vorzeichenlose 12-Bit-Zahlen

- `unsigned` vor `_BitInt`.
- Das Ergebnis soll in der Form `c: 0x123` erscheinen. Welcher Spezifizierer mit welchem Flag erzeugt das `0x`?

## 05.04 l) und m) `_Complex`

- Real- und Imaginärteil liegen hintereinander. Also doppelte Größe.
- `I` bzw. `_Complex_I` aus `<complex.h>`.

## 05.04 n) `_Decimal32`

- Mit clang kommt ein Fehler, mit gcc nicht. Warum?

## 05.04 o) und p) 1,1 · 1,1

- Warum ist 1,1 im Binärsystem nicht exakt darstellbar?
- In p muss **jedes** Literal das Suffix `DD` tragen, sonst wird es als `double` gerundet.
