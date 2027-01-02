Hinweise zu den Programmieraufgaben 09.07 e–i (Skript S. 295–303). Keine fertige Lösung, nur Denkanstöße.

> **Hinweis:** Im Skript sind die Buchstaben doppelt vergeben: `strchr` (e), `strrchr` (f), dann `strcspn` noch einmal e) und `strspn` f), danach `strpbrk` g), `my_2nd_strrchr` h), `strrcnxchng` i).

## `my_strchr`

- Die Null gehört zur Zeichenkette. Die Suche nach `'\0'` muss einen Zeiger auf das Ende liefern.
- Also in der Schleife **zuerst** auf `c` prüfen, **dann** auf das Ende.
- `s` ist `const char *`, zurückgegeben wird `char *`: Cast nötig.

## `my_strrchr`

- Nicht beim ersten Treffer aufhören: Treffer in einer Variablen merken und bis zum Ende weiterlaufen.
- Startwert der Variable: `NULL`.

## `my_strcspn`

- Für jedes Zeichen von `s1` eine innere Schleife über `s2`.
- Beim ersten Treffer den Index zurückgeben. Kein Treffer: die Länge von `s1`.
- Test: `abcdefghijk`, `gfe` → 4.

## `my_strspn`

- Das Gegenteil: abbrechen beim ersten Zeichen, das **nicht** in `s2` vorkommt.
- Eine Merkvariable `gefunden` für die innere Schleife hilft.
- Test: `Hallo`, `aH` → 2.

## `my_strpbrk`

- Wie `strcspn`, aber Zeiger statt Index zurückgeben. `NULL`, wenn nichts gefunden wird.

## `my_2nd_strrchr`

- Zwei Merkvariablen: letztes und vorletztes Vorkommen.
- Bei jedem Treffer: Das bisher letzte wird zum vorletzten.
- Test: `Zeichenkette`, `e` → `ette`.

## `strrcnxchng`

- Mit `strlen(s1) - 1` beginnen und rückwärts bis 0 laufen. Der Index muss dann `int` sein, nicht `size_t` (sonst gibt es keinen Wert unter 0).
- Nur Zeichen aus `s2` zählen. Jedes n-te davon ersetzen (`zaehler % n == 0`).
- Test: das Beispiel aus dem Skript mit `ab`, `X`, `n = 3`.
