Hinweise zu den Programmieraufgaben 10.03 a–b und 10.04 a (Skript S. 314–319). Keine fertige Lösung, nur Denkanstöße.

## 10.03 a) Codebeispiel `int i; long l;`

- Warum liegt `l` bei Offset 8 und nicht bei 4?
- Denke an ein **Array** dieser Struktur: Wo stünde `s[1].l` ohne Padding?

## 10.03 b) `char c1; int i; char c2;`

- Ein `int` muss an einer durch 4 teilbaren Adresse beginnen. Wo liegt `i` also nach `c1`?
- Die Gesamtgröße muss ein Vielfaches des größten Elements sein (hier 4).
- Zähle die Padding-Bytes: nach `c1` und am Ende.
- Umsortieren: größtes Element zuerst, die beiden `char` zusammen.
- Adressen mit `%p` und `(void *) &s.c1` usw. ausgeben, Größe mit `%zu`.

## 10.04 a) Array von Strukturen

- `Song songs[100];` und ein Zähler `n`.
- Zugriff auf Element $i$: `songs[i].name`, `songs[i].duration`.
- Die Beispielausgabe zeigt: Dauer 0 beendet die Eingabe, und dieser Eintrag wird nicht ausgegeben.
- Ausgabe wie in 10.01 b mit `%02d:%02d`.
