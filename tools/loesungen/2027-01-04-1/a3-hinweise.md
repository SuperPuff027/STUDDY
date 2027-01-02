Hinweise zu den Programmieraufgaben 06.05 a–e (Skript Kapitel 6.5, Tabelle der Spezifizierer auf S. 201).

- `scanf` braucht **Adressen**: `&a`. Bei einem `char`-Array ist der Name schon die Adresse, also kein `&`.
- Aufforderung zuerst mit `printf("a: ");` ausgeben, dann einlesen.
- Längenangabe passend zum Typ wählen. Anders als bei `printf` unterscheidet `scanf` zwischen `float` und `double`.
- In e die Breite so wählen, dass im Array noch Platz für die terminierende Null bleibt.
