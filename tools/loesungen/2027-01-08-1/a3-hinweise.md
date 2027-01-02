Hinweise zu den Programmieraufgaben 05.06 a–i (Skript S. 136–143).

## 05.06 c), d), e) Präfixe

- Dezimal ohne Präfix, hexadezimal mit `0x`, binär mit `0b` (seit C23).
- Achtung bei e): Eine führende `0` vor einer Dezimalzahl macht sie **oktal**.

## 05.06 g) Rechnung als `long long`

- `0x75b2d0a5 + 0xfc892401` passt nicht in 32 Bit. Welchen Typ wählt der Compiler ohne Suffix für jedes Literal?
- Das Ergebnis soll `0x1723bf4a6` sein. Welches Suffix erzwingt `long long`?

## 05.06 i) 16-Bit vorzeichenlos

- Muster aus h): `int32_t` mit `INT32_C`, `uint64_t` mit `UINT64_C`. Übertrage auf 16 Bit ohne Vorzeichen.
- Was passiert bei `a + a`, wenn das Ergebnis wieder in 16 Bit gespeichert wird?
