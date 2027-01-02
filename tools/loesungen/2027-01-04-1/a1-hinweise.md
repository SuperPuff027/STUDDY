Hinweise zu den Programmieraufgaben 06.01 a und 06.02 a–e (Skript „Programmieren in C“, Kapitel 6.1 und 6.2). Die Randkennung ist das Verzeichnis im Repo.

## 06.01 a: `times2`
- Aufbau einer Definition: Rückgabetyp, Name, Parameterliste mit Typ, Rumpf mit `return`.
- Hier: Parameter und Rückgabe sind `double`.
- Im `main` steht der Aufruf rechts vom `=`, die Variable links.

## 06.02 a
Nur übersetzen und ausführen. Erwartet: `Doppelter Wert: 10`.

## 06.02 b und c: Vorwärtsdeklaration
- Die Fehlermeldung sagt: Beim Aufruf in Zeile 10 kennt der Compiler die Funktion noch nicht.
- Eine Deklaration ist der Funktionskopf **ohne Rumpf**, mit Semikolon.
- Für c diese Zeile einfach ein zweites Mal hinschreiben.

## 06.02 c (Verzeichnis): Mehrfachdefinition
Nur die Fehlermeldung lesen. Was ist der Unterschied zwischen zwei Deklarationen und zwei Definitionen?

## 06.02 d: gleicher Name, anderer Typ
- Übersetzen und die Meldung lesen. Woran unterscheidet C Funktionen (S. 185)?
- Für die Auswahlfrage: Nur eine Antwort ist richtig. Eine Compiler-Option wie `-allow_function_overload` gibt es nicht.

## 06.02 e: `_Generic`
- Das Makro steht im Skript fast fertig auf S. 192. Übernimm es oben in die Datei.
- Danach zwei normale Funktionen `wert_verdoppeln_int` und `wert_verdoppeln_double` definieren.
- Die Backslashs am Zeilenende nicht vergessen.
