Hinweise zu den Programmieraufgaben 09.07 a–d (Skript S. 291–294). Keine fertige Lösung, nur Denkanstöße.

## Allgemein

- Alle vier Funktionen laufen bis zur terminierenden Null. Eine Länge wird nicht übergeben.
- Schreibe sie ohne `<string.h>`-Funktionen, nur mit Schleifen und Indizes (oder Zeigern).

## a) `my_strlen`

- Zähler bei 0 starten und erhöhen, solange `s[n] != '\0'`.
- Rückgabetyp `size_t`, ausgegeben mit `%zu`.

## b) `my_strcpy`

- Zeichen für Zeichen kopieren, **einschließlich** der Null.
- Die Null muss kopiert werden, **bevor** die Schleife abbricht. Eine `do … while`-Schleife oder die Prüfung nach der Zuweisung hilft.
- Rückgabe ist `dst`, nicht ein weitergeschobener Zeiger.

## c) `my_strcat`

- Zuerst das Ende von `s1` suchen (wie bei `strlen`).
- Ab dort `s2` hineinkopieren, wie bei `strcpy`.

## d) `my_strcmp`

- Weiterlaufen, solange beide Zeichen gleich sind **und** das Ende noch nicht erreicht ist.
- Danach die Differenz der beiden Zeichen an dieser Stelle zurückgeben.
- Sind beide Zeichenketten gleich, stehen am Ende zwei Nullen: Die Differenz ist dann automatisch 0.
- Test aus dem Skript: `abc`, `def` → −3.
