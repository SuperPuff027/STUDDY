Hinweise zu den Programmieraufgaben 05.09 a–f (Skript Kapitel 5.9, S. 179–184). Alle Teile sind Codebeispiele zum Nachvollziehen.

- a: Was ist der Unterschied zwischen Initialisierung und Zuweisung?
- b: Der Compiler warnt bei `int *b = &a;`. Welcher Qualifizierer geht dabei verloren? Warum darf die zweite Ausgabe trotzdem 1 sein?
- c: Was ändert `const int *b`?
- Liste S. 181: Überlege selbst, wo das `const` stehen muss, damit der **Zeiger** konstant ist und nicht der `int`. Tipp: von rechts nach links lesen.
- d: Wo liegt eine globale Konstante im Speicher? Was passiert beim Schreiben dorthin?
- e und f: Übersetze mit `clang -O3 -S p.c` und schau in `p.s`. Wie viele Subtraktionen stehen drin, und wird `b` auf den Stack geschrieben?
