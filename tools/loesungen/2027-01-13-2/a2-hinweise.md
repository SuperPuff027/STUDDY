Hinweise zu den Programmieraufgaben 09.04 a–k (Skript S. 267–273). Keine fertige Lösung, nur Denkanstöße.

## 09.04 a) und b) `argv` und die Zeigerliste

- `argv[i]` ist ein Zeiger (auf die Zeichenkette). `&argv[i]` ist die Stelle, an der dieser Zeiger steht.
- Wie groß ist ein Zeiger auf einem 64-Bit-System? Das ist der Abstand.
- `argv[argc]` ist immer der Nullzeiger.

## 09.04 c) Parameter rückwärts

- Bei `argc - 1` anfangen, bei 1 aufhören (`argv[0]` ist der Programmname).

## 09.04 d) Bis zum Nullzeiger

- Als Bedingung nur `argv[i]`. Der Nullzeiger ist „falsch“.

## 09.04 e) Summe mit `atoi`

- Summenvariable mit 0 initialisieren.
- Über alle Parameter ab Index 1 laufen, jeden mit `atoi` umwandeln und addieren.

## 09.04 f)–i) Fragen zu `char eingabe[21]` und `%20s`

- 21 Elemente `char`. Wie viele davon braucht die terminierende Null, wenn man Text speichert?
- Was ist `char` für ein Zahlentyp? Ist er vorzeichenbehaftet? (Hängt vom System ab.)
- `%20s` liest ein **Wort** (bis zum Leerraum), höchstens 20 Zeichen.
- Was ist der Wert einer Array-Variable?
- Die Schleife in f) läuft immer bis 20, egal wie lang die Eingabe ist. Was steht hinter der Null?

## 09.04 j) Nur bis zur Null ausgeben

- Nur die Bedingung der `for`-Schleife ändern.

## 09.04 k) Länge bestimmen

- Zähler hochzählen, solange das Zeichen nicht `'\0'` ist. Eine `for`-Schleife mit leerem Rumpf reicht.
