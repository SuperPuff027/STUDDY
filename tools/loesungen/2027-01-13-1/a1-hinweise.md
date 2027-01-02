Hinweise zu den Programmieraufgaben 08.01 a–b (Skript S. 238–240). Keine fertige Lösung, nur Denkanstöße.

## 08.01 a) `if`/`else`

- Eine Bedingung, zwei Zweige. Die Texte enden jeweils mit `\n`.
- Was wird bei Eingabe 0 ausgegeben? (Nicht kleiner Null.)

## 08.01 b) Quadratische Gleichung $ax^2 + bx + c = 0$

- Die Kommentare im Gerüst geben die Verschachtelung vor: außen `if (a == 0)` … `else` ….
- Lineare Gleichung: drei Fälle ($b = c = 0$; nur $b = 0$; $b \ne 0$).
- Quadratisch: Diskriminante $d = b^2 - 4ac$.
- $d$ „gleich 0“ mit einer Umgebung prüfen: $-10^{-10} < d < 10^{-10}$. Warum nicht `d == 0`?
- Lösungsformel $x_{1,2} = \frac{-b \pm \sqrt d}{2a}$. **Klammern** um den Nenner!
- `sqrt` braucht `math.h`, beim Übersetzen `-lm`.
- Alle acht Testfälle unter der Aufgabe durchgehen, besonders $a = -1$, $b = 0$, $c = 4$ (Reihenfolge von x1 und x2).
