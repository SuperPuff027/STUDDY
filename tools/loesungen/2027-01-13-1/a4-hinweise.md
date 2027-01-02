Hinweise zu Programmieraufgabe 08.03 b (Skript S. 248–249): `while`-Schleife im Maschinencode. Keine fertige Lösung, nur Denkanstöße.

- Übersetzen, ausführen (es passiert sichtbar nichts), dann `objdump -d --disassemble=main p`.
- Suche im Listing: Wo wird `i` mit 10 initialisiert? Wo wird auf 0 geprüft? Wo wird dekrementiert? Wo ist der Rücksprung?
- Vergleiche die Befehlslängen: Bei ARM ist jeder Befehl 4 Byte lang. Wie lang sind die x86-64-Befehle? Rechne die Adressdifferenzen aus.
- Sprungziele bei x86 sind relativ zur Adresse des **nächsten** Befehls. Prüfe damit `jmp 1142` und `je 115c` nach.
- Das Listing auf deinem Rechner kann andere Adressen haben. Die Struktur bleibt gleich.
