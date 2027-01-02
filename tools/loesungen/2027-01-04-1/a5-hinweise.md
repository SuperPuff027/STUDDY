Hinweise zu den Programmieraufgaben 06.05 k–m (Skript Kapitel 6.5, S. 210–212).

## 06.05 k
Nur nachvollziehen: `%s` stoppt am Leerzeichen, `%d` überspringt führende Leerzeichen.

## 06.05 l: „05 01 Erster Mai“
- Zwei Zahlen mit `%d`. Führende Nullen stören nicht.
- Der Feiertagsname enthält ein Leerzeichen, also nicht `%s`. Welcher Formatstring aus j liest bis zum Zeilenende?
- Breite für `name[50]` beachten.

## 06.05 m: „05-01-Erster Mai“
- Der Bindestrich soll gelesen, aber nirgends gespeichert werden.
- Zuweisungsunterdrückung: `*` direkt nach `%`. Für diese Platzhalter gibt es **keinen** Zeiger-Parameter.
