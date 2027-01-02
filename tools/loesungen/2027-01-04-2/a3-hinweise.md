Hinweise zu den Programmieraufgaben 05.08 g–l (Skript Kapitel 5.8, S. 169–173).

## 05.08 g und h
Nur nachvollziehen. In h: Um wie viele Bytes ist `p + 1` größer als `p`? Warum genau so viele?

## 05.08 i und j: Abstand in Byte
- Zwei aufeinanderfolgende Datenworte bekommt man sicher mit einem Array mit zwei Elementen.
- Der Abstand zweier Zeiger zählt **Objekte**, nicht Bytes. Damit Bytes herauskommen, beide Adressen vorher in `char *` umwandeln (ein `char` ist 1 Byte).
- Spezifizierer für einen Zeigerabstand: Längenangabe `t` (Tabelle S. 97).

## 05.08 k: erstes Byte von `i`
- Adresse von `i` als Zeiger auf **ein Byte** deuten: Cast nach `unsigned char *`.
- Dann dereferenzieren.
- Hex mit `0x` davor: Flag `#`. Längenangabe `hh` für ein Byte.

## 05.08 l: das Byte mit 0x12
Bei Little Endian liegt das höchstwertige Byte an der höchsten Adresse. Wie viele Bytes liegt es hinter `&i`? Zeigerarithmetik auf einem `unsigned char *` zählt in Bytes.
