Hinweise zu den Programmieraufgaben 04.06 a–l (Skript S. 88–98). Die Randkennung ist das Verzeichnis im Repo.

## 04.06 a: „Hallo“ ausgeben
`printf` ist in `stdio.h` deklariert, also vor `main` einbinden. Zeilenumbruch: `\n`.

## 04.06 b und c: Deklaration von `printf`
- `clang -E p.c > ausgabe.txt` führt nur den Präprozessor aus. In `ausgabe.txt` nach `printf (` suchen.
- In c die gefundene Zeile statt `#include` einsetzen. Gegenprobe: ganz ohne Deklaration übersetzen und die Meldung lesen.

## 04.06 d: `a = 123` mit `d`, `u`, `x`, `o`, `c`
Fünf `printf`-Aufrufe mit demselben Format `"a: %…\n"`. Nachrechnen:
- 123 in Hex (durch 16 teilen) und in Oktal (durch 8 teilen).
- Bei `%c`: Welches Zeichen steht in der ASCII-Tabelle an Stelle 123?

## 04.06 e und f: `0xffffffff`
- Wie viele Bits sind gesetzt? Wie liest man dieses Muster als vorzeichenbehaftete Zahl im Zweierkomplement, wie als vorzeichenlose Zahl?
- In f das Literal direkt als Parameter einsetzen, ohne Variable.

## 04.06 g: `'A'` dreimal
Derselbe Parameter `'A'` mit `%c`, `%d` und hex. Das `0x` vor der Hexzahl steht im Formatstring. Einfache Anführungszeichen im Formatstring brauchen kein Escaping.

## 04.06 h: ASCII[100]
`%c` bekommt eine Ganzzahl und gibt das Zeichen an dieser Tabellenposition aus.

## 04.06 i und j: integer promotion
Nur nachvollziehen: Das Vorzeichenbit von `char b = 0xff` wird beim Erweitern auf 32 Bit mitkopiert.

## 04.06 k: `unsigned char`
Nur den Typ der beiden Variablen ändern. Womit wird jetzt beim Erweitern aufgefüllt?

## 04.06 l: Längenangabe
Tabelle auf S. 97: Welche Längenangabe steht für `char`? Sie kommt direkt vor das `x`.
