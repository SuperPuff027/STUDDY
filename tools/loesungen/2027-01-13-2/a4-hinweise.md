Hinweise zu den Programmieraufgaben 09.05 f–i (Skript S. 282–287). Keine fertige Lösung, nur Denkanstöße.

## 09.05 f) Binär-String

- Wie 08.05 d, nur schreibst du `'0'` oder `'1'` in `s[i]` statt `printf`.
- Das MSB kommt an Index 0. Welche Schiebeweite gehört zu Index $i$?
- Terminierende Null an Index 32 nicht vergessen.

## 09.05 g) Hex-String

- `s[0] = '0'`, `s[1] = 'x'`, dann 8 Hex-Ziffern.
- Eine Hex-Ziffer sind 4 Bit. Maske `0xf`.
- Umwandlung Zahl → Zeichen: Tabelle `"0123456789abcdef"` und indizieren.
- Bei −4 soll `0xfffffffc` herauskommen. Mit welchem Typ vermeidest du Probleme beim Rechtsschieben?

## 09.05 h) `float` binär

- Die Bits bekommst du mit `*((int*)(&f))` (Skript S. 284), besser `unsigned int`.
- Nach Bit 31 (Vorzeichen) und nach Bit 23 (letztes Exponentenbit) ein Leerzeichen einfügen.
- Zwei Indizes: Bitnummer und Schreibposition im String laufen nicht gleich.

## 09.05 i) Römische Zahlen

- Hilfsfunktion `wert(char)`, die 1, 5, 10, … liefert, −1 bei ungültigem Zeichen, und Kleinbuchstaben vorher umwandelt.
- Jeweils zwei Zeichen ansehen: Ist das rechte größer, ist es ein Subtraktionspaar (z. B. IV), sonst einfach addieren.
- Gültige Paare: nur I vor V/X, X vor L/C, C vor D/M.
- Ungültig codiert sind z. B. `IIIII` (mehr als vier gleiche), `IIX` (zwei kleinere vor einer größeren), `VX` (falsche Reihenfolge).
- Teste MDCX = 1610 und MCMXC = 1990 aus dem Skript.
