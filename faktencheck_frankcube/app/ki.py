"""KI-Prüfung eines Punktes mit der Claude API (offizielles Python-SDK).

Ohne Zugangsdaten (ANTHROPIC_API_KEY oder `ant auth login`) ist die
Funktion abgeschaltet; die App läuft dann ohne neue KI-Prüfungen.
"""
import json
import os
from datetime import datetime
from pathlib import Path

MODELL = os.environ.get("KI_MODELL", "claude-opus-5-6")
WEBSUCHE_ERLAUBT = os.environ.get("KI_WEBSUCHE", "1") != "0"
KONTEXT = (Path(__file__).parent / "kontext_bi.md").read_text(encoding="utf-8")

BEWERTUNGEN = ["korrekt", "braucht Einordnung", "irreführend", "widersprüchlich",
               "unbelegt", "falsch", "nicht prüfbar"]

def _feld(werte):
    return {"type": "object",
            "properties": {"wert": {"type": "string", "enum": werte}, "text": {"type": "string"}},
            "required": ["wert", "text"], "additionalProperties": False}


SCHEMA = {
    "type": "object",
    "properties": {
        "bewertung": {"type": "string", "enum": BEWERTUNGEN},
        "kurz": {"type": "string"},
        "begruendung": {"type": "array", "items": {"type": "string"}},
        "belege": {"type": "array", "items": {"type": "string"}},
        "fragen": {"type": "array", "items": {"type": "string"}},
        "raster": {
            "type": "object",
            "properties": {
                "bi": _feld(["ja", "teilweise", "nein", "unbekannt", "nicht zutreffend"]),
                "eigen": _feld(["deckt sich", "früher anders", "stützt die Kritik", "keine", "unbekannt"]),
                "wirklichkeit": {
                    "type": "object",
                    "properties": {
                        "wert": {"type": "string", "enum": ["stimmt", "teilweise", "stimmt nicht", "offen"]},
                        "relevanz": {"type": "string", "enum": ["relevant", "wenig relevant", "lenkt ab"]},
                        "text": {"type": "string"},
                    },
                    "required": ["wert", "relevanz", "text"], "additionalProperties": False,
                },
                "argumentation": _feld(["sauber", "einseitig", "Scheinargument"]),
                "weggelassen": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["bi", "eigen", "wirklichkeit", "argumentation", "weggelassen"],
            "additionalProperties": False,
        },
    },
    "required": ["bewertung", "kurz", "begruendung", "belege", "fragen", "raster"],
    "additionalProperties": False,
}

SYSTEM = f"""Du prüfst für die Bürgerinitiative „Lebenswertes Schlüchtern“ (BI) Aussagen der Webseite frankcube.de des Vorhabenträgers Frank Cube UG / Argaman Group zum geplanten Kraftwerk in Schlüchtern und zum Rechenzentrum in Birstein.

Ziel: Für jede Aussage soll klar werden, ob sie korrekt ist, falsch ist oder eine Einordnung braucht. Sei fair: Wo der Vorhabenträger recht hat, sag es; wo die BI selbst falsch lag, sag es auch. Die BI will eine sachliche, belegte Grundlage, keine Polemik.

Bewertungsskala:
- korrekt: stimmt nach den Quellen.
- braucht Einordnung: im Kern richtig oder plausibel, aber ohne Zusammenhang schief (Relation, Bedingung, Zeitpunkt fehlt).
- irreführend: einzelne Teile mögen stimmen, der Gesamteindruck ist falsch, oder es ist ein Werturteil, das als Tatsache auftritt.
- widersprüchlich: widerspricht eigenen früheren Angaben des Projektierers oder der Stadt.
- unbelegt: Behauptung ohne öffentlichen Beleg (Planwert, Zusage ohne Vertrag).
- falsch: widerlegt durch Quellen.
- nicht prüfbar: mit verfügbaren Quellen nicht entscheidbar.

Prüfraster (für jede Aussage ausfüllen):
1. bi – Hat die BI das, was die Seite als „Fiktion“ hinstellt, überhaupt je so dargestellt? (ja / teilweise / nein / unbekannt; „nicht zutreffend“, wenn die Aussage keine Kritik widerlegt). Fundstelle nennen. Achte auf Strohmann-Argumente.
2. eigen – Haben Projektierer, BM Möller oder die Stadt das früher selbst so oder anders dargestellt? („deckt sich“, „früher anders“, „stützt die Kritik“ = eigene frühere Angaben belegen die Kritik, „keine“, „unbekannt“). Mit Datum.
3. wirklichkeit – Stimmt der behauptete „Fakt“ überhaupt, und ist er für die Frage relevant oder lenkt er ab?
4. argumentation – Wird sauber argumentiert, oder werden Scheinargumente positiv verkauft und Nachteile kleingespielt? („sauber“, „einseitig“, „Scheinargument“).
5. weggelassen – Was wird kleingespielt oder gar nicht erst benannt? Stichpunkte.

Regeln: Kurzfazit in 1–3 Sätzen. Begründung als einzelne, knappe Punkte. Belege mit genauer Fundstelle (Dokument, Datum, Seite oder URL). Eigene Rechnungen als „Rechnung der KI“ kennzeichnen. Unsicheres als offene Frage aufschreiben. Deutsch, klare kurze Sätze, Daten immer mit Jahr. Den Begriff „H2-ready“ nicht verwenden. Private Mitteilungen nicht zitieren. Berücksichtige Notizen und Prüfaufträge der Redaktion vorrangig.

Prüfgrundlage der BI:
{KONTEXT}"""


def verfuegbar():
    try:
        import anthropic  # noqa: F401
    except ImportError:
        return False
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN") or os.environ.get("ANTHROPIC_PROFILE"):
        return True
    return Path.home().joinpath(".config", "anthropic").exists()


def _punkt_text(punkt, auftrag):
    zeilen = [f"Seite auf frankcube.de: {punkt.get('seite')} ({punkt.get('quelle_url', '')})",
              f"Themenbereich: {punkt.get('bereich')} · Standort: {punkt.get('standort')}"]
    if punkt.get("fiktion"):
        zeilen.append(f"Von der Seite als „Fiktion“ bezeichnete Kritik: {punkt['fiktion']}")
    zeilen.append(f"Zu prüfende Aussage: {punkt.get('aussage')}")
    for k in punkt.get("ki", [])[-3:]:
        zeilen.append(f"\nFrühere KI-Einschätzung ({k.get('zeit', '')[:10]}, {k.get('bewertung')}): {k.get('kurz')}")
        zeilen += [f"- {b}" for b in k.get("begruendung", [])]
    if punkt.get("notizen"):
        zeilen.append("\nNotizen und Ergänzungen der Redaktion:")
        zeilen += [f"- ({n.get('zeit', '')[:10]}, {n.get('autor') or 'Redaktion'}) {n.get('text')}" for n in punkt["notizen"]]
    r = punkt.get("redaktion") or {}
    if r.get("bewertung"):
        zeilen.append(f"\nAktuelle Bewertung der Redaktion: {r['bewertung']} – {r.get('fazit', '')}")
    zeilen.append("\nPrüfauftrag: " + (auftrag.strip() or "Prüfe die Aussage neu und bewerte sie. Berücksichtige die Notizen."))
    return "\n".join(zeilen)


def pruefen(punkt, auftrag="", websuche=True):
    import anthropic
    client = anthropic.Anthropic()
    tools = []
    if websuche and WEBSUCHE_ERLAUBT:
        tools.append({"type": "web_search_20260318", "name": "web_search", "max_uses": 5,
                      "user_location": {"type": "approximate", "country": "DE"}})
    messages = [{"role": "user", "content": _punkt_text(punkt, auftrag)}]
    for _ in range(4):  # pause_turn bei langer Websuche fortsetzen
        params = dict(
            model=MODELL, max_tokens=32000, system=SYSTEM, messages=messages,
            output_config={"effort": "high", "format": {"type": "json_schema", "schema": SCHEMA}},
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        )
        if tools:
            params["tools"] = tools
        with client.beta.messages.stream(**params) as stream:
            antwort = stream.get_final_message()
        if antwort.stop_reason == "pause_turn":
            messages = messages + [{"role": "assistant", "content": antwort.content}]
            continue
        break
    if antwort.stop_reason == "refusal":
        raise RuntimeError("Die KI hat die Prüfung abgelehnt.")
    if antwort.stop_reason != "end_turn":
        raise RuntimeError(f"Keine verwertbare Antwort ({antwort.stop_reason}). Bitte erneut versuchen.")
    text = next(b.text for b in reversed(antwort.content) if b.type == "text")
    daten = json.loads(text)
    daten.update(zeit=datetime.now().astimezone().isoformat(timespec="seconds"),
                 modell=antwort.model, art="Neuprüfung", auftrag=auftrag.strip(),
                 websuche=bool(tools))
    return daten
