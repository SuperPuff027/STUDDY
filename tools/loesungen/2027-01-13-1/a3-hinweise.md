Hinweise zu den Schleifenaufgaben 08.03 a, c, 08.04 a–b, 08.05 a–d, 08.06 a–b (Skript S. 247–256). Keine fertige Lösung, nur Denkanstöße.

## 08.03 c) Gerade Zahlen 20 bis 40

- Startwert 20, Bedingung mit `<=`, Schrittweite 2. Oder Schrittweite 1 und mit `% 2` filtern.
- Jede Zahl in eine eigene Zeile.

## 08.04 b) „Hallo!“ mit `do`-`while`

- Der Rumpf läuft mindestens einmal, genau das will die Aufgabe.
- Einlesen eines Zeichens: `scanf(" %c", &c)`. Warum das Leerzeichen?
- Abbruchbedingung: Was genau soll die Schleife beenden? Nur `n`.
- Strichpunkt nach `while(…)` nicht vergessen.

## 08.05 c) Alphabet

- Zeichen sind Zahlen. `'a' + 1` ist `'b'`.
- Schleifenvariable von `'a'` bis einschließlich `'z'`, Ausgabe mit `%c`.

## 08.05 d) Zahl binär ausgeben

- Nur `%d` ist erlaubt. Du gibst also jedes Bit einzeln als 0 oder 1 aus.
- 32 Bit, beginnend beim MSB (Bit 31) bis Bit 0.
- Bit $i$ holen: nach rechts schieben und mit einer Maske verknüpfen.
- Test: −123 muss mit lauter Einsen beginnen (Zweierkomplement).

## 08.03 a, 08.04 a, 08.05 a–b, 08.06 a–b

- Codebeispiele. Jeweils vorhersagen, was ausgegeben wird, dann laufen lassen.
- Bei 08.06 b: Wohin springt `continue` in einer `for`-Schleife genau?
