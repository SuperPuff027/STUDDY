Hinweise zu den Programmieraufgaben 06.05 f–j (Skript Kapitel 6.5, „Von scanf konsumierte Zeichen“, S. 206).

## 06.05 f und g
Nur ausführen und nachvollziehen. Frage jeweils: Welche Zeichen bleiben nach dem `scanf`-Aufruf im stdio-Puffer?
- f: `%5s` liest höchstens 5 Zeichen.
- g: Die Enter-Taste erzeugt ein `'\n'`. `%c` liest genau ein Zeichen, auch Whitespace.

## 06.05 h
Ein Leerzeichen im Formatstring überspringt beliebig viele Whitespaces. Wohin gehört es?

## 06.05 i
Nur ausführen: `%s` hört beim ersten Leerzeichen auf.

## 06.05 j
Der Formatstring `%[^\n]` liest alles bis zum Zeilenumbruch. Die Breite für das Array nicht vergessen.
