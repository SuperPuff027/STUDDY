Hinweise zu den Programmieraufgaben 09.07 j–k (Skript S. 304–307). Keine fertige Lösung, nur Denkanstöße.

## j) Matrikelnummer mit `sscanf`

- Die ersten beiden Felder (Nachname, Vorname) brauchst du nicht. Mit `%*[^;]` werden sie gelesen und verworfen.
- Dazwischen steht jeweils ein `;`, das im Formatstring wörtlich stehen muss.
- Danach `%d`. Rückgabewert von `sscanf` zählt nur die zugewiesenen Werte, hier also 1.

## k) CSV-Datei auswerten

- Die erste Zeile ist die Überschrift: einmal `fgets` aufrufen und verwerfen.
- Dann in einer Schleife `fgets`, bis `NULL` kommt.
- Zeilenende in CSV ist `"\r\n"`. Mit `strcspn(zeile, "\r\n")` beides abschneiden.
- Ein `sscanf` mit `%49[^;]` für die Namen, `%d` für die Matrikelnummer und 7-mal `%lf`.
- Rückgabewert prüfen (10), damit leere oder kaputte Zeilen übersprungen werden.
- Ausgabe mit `%.2f`. Datei am Ende mit `fclose` schließen.
