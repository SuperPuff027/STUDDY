Hinweise zu den Programmieraufgaben 05.06 j–m (Skript S. 144–156).

## 05.06 j) Elementarladung

- 64 Bit Gleitkomma ist welcher Typ? Der Exponent wird mit `e` geschrieben.

## 05.06 k) hexadezimale Gleitkommazahlen

- Hexadezimale Gleitkomma-Literale brauchen den Exponenten-Trenner `p`, die Basis des Exponenten ist **2**.
- $\cdot 2^4$ ist dasselbe wie eine Hex-Stelle nach links schieben.
- Suffix für `float`?

## 05.06 l) π hexadezimal

- `0x400921fb54442d18` ist das **Bitmuster**, kein Wert. Zerlege es nach IEEE 754: 1 Bit Vorzeichen, 11 Bit Exponent (Bias 1023), 52 Bit Bruchteil.
- Daraus lässt sich ein hexadezimales Gleitkomma-Literal der Form `0x1.…p…` bauen.

## 05.06 m) ß in UTF-8

- Im Hex-Editor siehst du 2 Byte. Codepoints U+0080 bis U+07FF werden als `110xxxxx 10xxxxxx` codiert.
- In einer Zeichenkette schreibt man ein Byte als `\x..`.
