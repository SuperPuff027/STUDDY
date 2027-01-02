Hinweise zu den Programmieraufgaben 04.05 a–d (Skript „Programmieren in C“, S. 82–87). Die Kennung am Rand (04.05 a, b, …) ist das Verzeichnis im Repo. Die Buchstaben im Aufgabentext zählen anders.

## 04.05 a: `main` ohne Parameter

- Zwei Schreibweisen vergleichen: `int main(void)` und `int main()`.
- Was bedeutet `void` in den Klammern? Was galt bei leeren Klammern bis C17 und was seit C23 (S. 82)?
- Beide Varianten mit `clang -o p p.c` übersetzen. Kommt eine Warnung oder ein Fehler?

## 04.05 b: Rückgabewert 0 und 1

- Die Rückgabe steht als letzte Anweisung im Rumpf von `main`.
- Nach `./p` liest `echo $?` den Rückgabewert des zuletzt ausgeführten Programms.

## 04.05 c: ohne `return`

- Was schreibt der C99-Standard für `main` ohne `return` vor (S. 86)?
- Vermutung zuerst aufschreiben, dann mit `echo $?` prüfen.

## 04.05 d: Programme verketten

- `p1 && p2`: p2 läuft nur, wenn p1 **0** zurückgibt. `p1 || p2`: p2 läuft nur, wenn p1 **nicht 0** zurückgibt.
- Der Gesamt-Rückgabewert ist der des zuletzt ausgeführten Programms.
- Finde heraus, welches Programm die Kette abbricht: nach jedem einzelnen Aufruf `echo $?`.
- An genau dieser Stelle muss aus `&&` ein `||` werden, damit der Rest trotzdem läuft.
