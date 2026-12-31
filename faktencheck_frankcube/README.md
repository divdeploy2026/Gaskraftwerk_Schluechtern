# Faktencheck frankcube.de

Karteikasten-App der BI Lebenswertes Schlüchtern: Jede Aussage der Projektierer-Webseite
frankcube.de (Stand 30.12.2026) ist eine Karte mit KI-Ersteinschätzung, Prüfraster,
Belegen, Notizen und redaktioneller Bewertung. Auswahl beliebiger Karten lässt sich als
Präsentation zeigen (Übersicht, dann eine Karte pro Seite) und als PDF drucken.

## Starten

```bash
docker compose up -d --build
# dann im Browser: http://localhost:8093
```

Ohne Docker geht es auch: `python3 app/server.py` (Python 3.10+, für die KI-Prüfung `pip install "anthropic>=2.25"`).

Die Daten liegen in `daten/arbeitsstand/faktencheck.json` (im Container `/daten`).
Bei jedem Speichern wird höchstens eine Sicherung pro Tag unter `daten/arbeitsstand/sicherungen/`
angelegt. Beim ersten Start wird der Arbeitsstand aus `daten/behauptungen_seed.json` erzeugt.

## KI-Prüfung einzelner Karten

Für „Erneut prüfen“ braucht der Server Zugang zur Claude API:

```bash
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
```

Im Docker-Betrieb den Schlüssel als Umgebungsvariable übergeben, z. B. in einer `.env`-Datei
neben `docker-compose.yml`: `ANTHROPIC_API_KEY=...`

| Variable | Standard | Bedeutung |
|---|---|---|
| `KI_MODELL` | `claude-opus-5-6` | Modell. Claude Opus 5.6 setzt 30 Tage Datenaufbewahrung bei Anthropic voraus; ohne diese `claude-opus-5-5` eintragen. |
| `KI_WEBSUCHE` | `1` | `0` schaltet die Websuche der KI ganz ab (sonst pro Prüfung wählbar). |
| `PORT` | `8093` | Port des Servers. |

Jede Prüfung bekommt die Karte, alle Notizen, den Prüfauftrag und die Quellenbasis
`app/kontext_bi.md` mit. Ergebnisse werden als Verlauf an der Karte gespeichert, die
redaktionelle Bewertung bleibt davon unberührt. Ohne API-Zugang zeigt die App stattdessen
„Prüfauftrag kopieren“: Text kopieren und im Projekt-Chat prüfen lassen.

## Bewertung

Skala: korrekt · braucht Einordnung · irreführend · widersprüchlich · unbelegt · falsch · nicht prüfbar.

Prüfraster je Karte:
1. **BI-Aussage?** Hat die BI das, was als „Fiktion“ hingestellt wird, je so gesagt?
2. **Eigene frühere Aussagen** von Projektierer und Bürgermeister: decken sie sich, oder stand es dort früher anders?
3. **Wirklichkeit:** Stimmt die Darstellung, und ist sie für die Frage überhaupt relevant?
4. **Argumentation:** sauber, einseitig oder Scheinargument?
5. **Weggelassen:** welche Nachteile oder Fakten nicht genannt werden.

## Ablauf

1. Karteikasten filtern (Bereich, Bewertung, Status, Argumentation, Suche).
2. Karte öffnen, Notizen ergänzen, ggf. mit Prüfauftrag erneut prüfen lassen.
3. Redaktionelle Bewertung + Fazit setzen, Status auf „freigegeben“.
4. Karten auswählen (Häkchen), als Set speichern, „Präsentieren“. Drucken ergibt A4 quer, eine Karte pro Seite.
5. Export: Markdown für Texte, JSON zur Sicherung oder Weitergabe (Import ebenfalls dort).

## Screenshots

Jede Karte zeigt den Original-Screenshot der Aussage von frankcube.de, die Stelle ist gelb
markiert (`app/static/screens/`, aufgenommen am 31.12.2026; die Karten zum Bild
„Fiktion / Wirklichkeit“ zeigen das Bild selbst mit Markierung). In der Präsentation kommt
mit „Screenshot zuerst“ pro Karte erst der Screenshot groß, danach die Folie mit kleinem
Screenshot, Aussage und Bewertung daneben. In der Karte kann ein eigener Screenshot
eingesetzt werden (wird in den Daten gespeichert).

Neu aufnehmen: `node werkzeuge/screenshots.js daten/behauptungen_seed.json app/static/screens`
(Playwright mit Chromium), danach `python3 werkzeuge/build_seed.py`.

## Neue Karten in einen bestehenden Arbeitsstand

Beim Start übernimmt der Server neue Karten und fehlende Screenshots aus
`daten/behauptungen_seed.json` in den Arbeitsstand. Vorhandene Karten mit Notizen und
Bewertungen bleiben, wie sie sind (erkannt am Wortlaut der Aussage).

## Inhalte neu erzeugen

`python3 werkzeuge/build_seed.py` baut `daten/behauptungen_seed.json` aus den Definitionen in
`werkzeuge/build_seed.py` und `werkzeuge/raster_seed.py`. Der Arbeitsstand wird dadurch nicht
überschrieben (bei Bedarf Datei in `daten/arbeitsstand/` löschen oder per Import einspielen).

Die Textauszüge der Webseite liegen in `quellen/frankcube_2026-12-30/`.

## Statische Fassung

`app/static/` funktioniert auch ohne Server (liest `seed.json`, speichert im Browser).
Diese Fassung ist die Vorschau im Projekt; KI-Prüfung dort nur über „Prüfauftrag kopieren“.
