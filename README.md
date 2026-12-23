# STUDDY

Browser-App (für Android-Chrome optimiert, installierbar), die mit zwei Lernblöcken am Tag durch den Lernplan bis zu den Klausuren im Februar 2027 führt.

Live: https://superpuff027.github.io/studdy/ · Testdatum: `?datum=2026-12-28`

- `data/plan.json`: Tage, Ruhetage, Klausuren, Zeiträume nach den Ferien, Zusammenfassungen
- `data/bloecke/<id>.json`: ein Block mit Themen, Aufgaben, Folien, Kurz-Zusammenfassung und Fragen
- `tools/build_data.py`: Schreibhilfe, erzeugt die JSON-Dateien aus `tools/inhalte/`
- Fortschritt nur im `localStorage` (`studdy.state`), Export/Import als Datei
- Keine Original-PDFs (Skripte, Klausuren, Übungsblätter) im Repo. Aufgaben stehen als Verweis (Klausur, Aufgabe, Seite).
- Zusammenfassungsseiten unter `zf/` und Schriften/KaTeX lokal (KaTeX: MIT-Lizenz, Nunito und Inter: SIL Open Font License)
