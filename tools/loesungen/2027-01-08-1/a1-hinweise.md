Hinweise zu den Programmieraufgaben 05.04 a–g (Skript S. 120–124). Keine fertige Lösung, nur Denkanstöße.

## 05.04 a) Wortbreiten der Ganzzahltypen

- Ersetze in `int a;` nacheinander den Typ und übersetze neu.
- `sizeof` liefert **Bytes**, das Programm multipliziert mit 8.
- Die Regel auf S. 120 hilft beim Plausibilitätscheck: `char` ≤ `short` ≤ `int` ≤ `long` ≤ `long long`.
- `signed` und `unsigned` allein sind Kurzformen für welchen Typ?

## 05.04 b) vorzeichenbehaftet, 16 Bit, Wert 5

- Welcher Typ hat auf x86_64 genau 16 Bit? Die Ausgabe mit `%hd` verrät ihn.
- Der Test `a = -1; int b = a;` muss −1 liefern, nicht 65535. Also kein `unsigned`.

## 05.04 c) vorzeichenlos, 32 Bit, Wert 123

- Der Test weist `0xffffffff` zu und erwartet danach 4294967295 in einem `long long`.
- Welcher Modifizierer sorgt dafür, dass das oberste Bit **nicht** als Vorzeichen gilt?

## 05.04 d) Gleitkomma-Wortbreiten

- Wie bei a), nur mit `float`, `double`, `long double`.
- `long double` ist auf x86_64 anders groß als auf einem ARM-Laptop. Achte auf den Rechner.

## 05.04 e) und f) 32 bzw. 64 Bit Gleitkomma

- Welcher Typ hat 32 Bit, welcher 64 Bit? (Ergebnis aus d.)
- Die Ausgabe nutzt `%.2f` bzw. `%.2lf`.

## 05.04 g) `bool`

- Der Fehler „use of undeclared identifier 'bool'“ kommt vom Standard, nicht vom Code.
- Welche Compiler-Option wählt C23 aus? Alternative vor C23: welcher Header?
