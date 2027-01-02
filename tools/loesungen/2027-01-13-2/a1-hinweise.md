Hinweise zu den Programmieraufgaben 09.02 a–b und 09.03 a–g (Skript S. 260–265). Keine fertige Lösung, nur Denkanstöße.

## 09.02 a) Teilweise initialisiertes Array

- Gibt man weniger Initialisierer an als Elemente, was steht dann in den restlichen?
- Ausgabe in einer `for`-Schleife über alle 10 Elemente.

## 09.02 b) Groß schreiben ohne Bibliothek

- Schleife bis zur terminierenden Null (`'\0'`), nicht bis zu einer festen Länge.
- Kleinbuchstabe: liegt zwischen `'a'` und `'z'`.
- Abstand zwischen `'a'` und `'A'` in der ASCII-Tabelle?
- Leerzeichen und `!` dürfen nicht verändert werden.

## 09.03 a) Adressen beobachten

- Um wie viel unterscheiden sich `a` und `a+1` in der Ausgabe? Wie groß ist ein `int`?
- In welcher Einheit rechnet `&a[1] - &a[0]`?

## 09.03 b) Differenz in Bytes

- Beide Adressen vor der Subtraktion in `char *` umwandeln. Ein `char` ist 1 Byte.

## 09.03 c) Bytes einzeln ausgeben

- Adresse von `l` holen, in `unsigned char *` umwandeln, dann wie ein Array mit 8 Elementen durchlaufen.
- Format für `0x01`: `%#04x` (die Breite 4 zählt das `0x` mit).
- Kommt zuerst `0x01` oder `0xef`? Daraus folgt die Byte-Reihenfolge.

## 09.03 d) Zahl als Zeichenkette

- `%s` erwartet ein `char *`. Was passiert, wenn man `&l` so umwandelt?
- Rechne die Zahl in Hex um und schau in die ASCII-Tabelle. Little Endian beachten.

## 09.03 f) und g) Mehrdimensionale Arrays

- Der **rechte** Index läuft im Speicher am schnellsten.
- `a[0][1][0]` liegt eine ganze „Zeile“ (4 Elemente) hinter `a[0][0][0]`, `a[1][0][0]` eine ganze „Ebene“ (4·4 Elemente).
- Mal Elementgröße: 1 Byte bei `char`, 4 Byte bei `int`. Hex addieren.
