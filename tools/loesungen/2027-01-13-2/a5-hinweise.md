Hinweise zu den Programmieraufgaben 09.06 a–d (Skript S. 288–290). Keine fertige Lösung, nur Denkanstöße.

## 09.06 a) Array kopieren

- Eine Schleife, `dst[i] = src[i]`.

## 09.06 b)–d) Duplikate

- Für jedes `src[i]` eine **innere** Schleife über alle `j < i`: Kam der Wert schon vor?
- Nach dem ersten Treffer reicht `break`.
- `dst` braucht einen eigenen Schreibindex `k` (b, c), weil nicht jedes Element kopiert wird. Bei d) hat `dst` dieselbe Länge wie `src`, dort passt `i`.
- Rückgabe: b) und c) Anzahl kopierter Elemente, d) Anzahl der Nullen.
- Test mit `{1, 7, 3, 9, 2, 7, 8, 3, -2, 7}`: b) `{7, 3, 7}`, c) 7 Elemente, d) 3 Nullen.
