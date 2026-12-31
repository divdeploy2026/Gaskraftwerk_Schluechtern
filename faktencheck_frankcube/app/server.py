#!/usr/bin/env python3
"""Faktencheck-Karteikasten: kleiner Webserver mit JSON-Ablage.

Start: python3 server.py   (Port über PORT, Datenordner über DATEN_DIR)
"""
import json
import os
import shutil
import threading
import traceback
import uuid
from datetime import datetime
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

import ki

BASIS = Path(__file__).resolve().parent
STATIC = BASIS / "static"
SEED = Path(os.environ.get("SEED_DATEI", BASIS.parent / "daten" / "behauptungen_seed.json"))
DATEN_DIR = Path(os.environ.get("DATEN_DIR", BASIS.parent / "daten" / "arbeitsstand"))
DATEI = DATEN_DIR / "faktencheck.json"
SPERRE = threading.Lock()


def jetzt():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def seed_ergaenzen(doc):
    """Neue Karten aus dem Seed in einen bestehenden Arbeitsstand übernehmen.

    Bestehende Karten (mit Notizen und Bewertungen) bleiben unverändert. Erkannt wird
    eine Karte am Wortlaut der Aussage; bei belegter Nummer wird hinten angehängt.
    """
    seed = json.loads(SEED.read_text(encoding="utf-8"))
    vorhanden = {p.get("aussage") for p in doc["punkte"]}
    ids = {p["id"] for p in doc["punkte"]}
    neu = 0
    nach_aussage = {p.get("aussage"): p for p in doc["punkte"]}
    for p in seed["punkte"]:
        if p.get("aussage") in vorhanden:
            alt = nach_aussage[p.get("aussage")]
            if p.get("screenshot") and "screenshot" not in alt:
                alt["screenshot"], alt["screenshot_info"] = p["screenshot"], p.get("screenshot_info")
                neu += 1
            continue
        if p["id"] in ids:
            nr = max([q["nr"] for q in doc["punkte"]] + [0]) + 1
            p = dict(p, id=f"P{nr:03d}", nr=nr)
        doc["punkte"].append(p)
        ids.add(p["id"])
        neu += 1
    return neu


def laden():
    if not DATEI.exists():
        DATEN_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copy(SEED, DATEI)
    return json.loads(DATEI.read_text(encoding="utf-8"))


def speichern(doc):
    DATEN_DIR.mkdir(parents=True, exist_ok=True)
    sicher = DATEN_DIR / "sicherungen"
    sicher.mkdir(exist_ok=True)
    tag = sicher / f"faktencheck_{datetime.now():%Y-%m-%d}.json"
    if DATEI.exists() and not tag.exists():
        shutil.copy(DATEI, tag)
    tmp = DATEI.with_suffix(".tmp")
    tmp.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(DATEI)


def finde(doc, pid):
    for p in doc["punkte"]:
        if p["id"] == pid:
            return p
    raise KeyError(pid)


def markdown(doc):
    def bew(p):
        r = p.get("redaktion") or {}
        if r.get("bewertung"):
            return r["bewertung"], r.get("fazit") or "", "Redaktion"
        k = p["ki"][-1] if p.get("ki") else {}
        return k.get("bewertung", "offen"), k.get("kurz", ""), "KI"
    z = [f"# {doc['meta']['titel']}", "", doc["meta"]["quelle"], "", f"Stand: {jetzt()[:10]}", ""]
    for p in doc["punkte"]:
        b, fazit, von = bew(p)
        z += [f"## {p['nr']}. {p['bereich']} ({p['seite']})", ""]
        if p.get("fiktion"):
            z += [f"*Von frankcube.de als Fiktion bezeichnet:* {p['fiktion']}", ""]
        z += [f"> {p['aussage']}", "", f"**Bewertung ({von}): {b}** – {fazit}", ""]
        k = p["ki"][-1] if p.get("ki") else None
        if k:
            z += [f"- {x}" for x in k.get("begruendung", [])]
            if k.get("belege"):
                z += ["", "Belege:"] + [f"- {x}" for x in k["belege"]]
        if p.get("notizen"):
            z += ["", "Notizen der Redaktion:"] + [f"- {n['text']}" for n in p["notizen"]]
        z += ["", f"Status: {p.get('status', '')}", ""]
    return "\n".join(z)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(STATIC), **kw)

    def log_message(self, fmt, *args):
        if "/api/" in (self.path or ""):
            super().log_message(fmt, *args)

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def _teile(self):
        return [t for t in urlparse(self.path).path.split("/") if t]

    def do_GET(self):
        t = self._teile()
        if t[:1] != ["api"]:
            if t == ["seed.json"]:
                return self._json(json.loads(SEED.read_text(encoding="utf-8")))
            return super().do_GET()
        if t == ["api", "status"]:
            return self._json({"server": True, "ki": ki.verfuegbar(), "modell": ki.MODELL,
                               "websuche": ki.WEBSUCHE_ERLAUBT, "bewertungen": ki.BEWERTUNGEN})
        if t == ["api", "daten"]:
            with SPERRE:
                return self._json(laden())
        if t == ["api", "export.md"]:
            with SPERRE:
                body = markdown(laden()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="faktencheck_frankcube.md"')
            self.end_headers()
            return self.wfile.write(body)
        self._json({"fehler": "unbekannt"}, 404)

    def do_POST(self):
        t = self._teile()
        try:
            daten = self._body()
            if t == ["api", "punkte"]:
                with SPERRE:
                    doc = laden()
                    nr = max([p["nr"] for p in doc["punkte"]] + [0]) + 1
                    p = dict(id=f"P{nr:03d}", nr=nr, seite=daten.get("seite", "Ergänzung"),
                             bereich=daten.get("bereich", "Sonstiges"), standort=daten.get("standort", "Schlüchtern"),
                             typ=daten.get("typ", "Behauptung"), fiktion=daten.get("fiktion") or None,
                             aussage=daten.get("aussage", ""), fundstelle=daten.get("fundstelle", ""),
                             quelle_url=daten.get("quelle_url", ""), ki=[], notizen=[], redaktion=None,
                             tags=[], status="neu")
                    doc["punkte"].append(p)
                    speichern(doc)
                return self._json(p, 201)
            if len(t) == 4 and t[:2] == ["api", "punkte"] and t[3] == "notiz":
                with SPERRE:
                    doc = laden()
                    p = finde(doc, t[2])
                    n = dict(id=uuid.uuid4().hex[:8], zeit=jetzt(), autor=daten.get("autor", ""), text=daten.get("text", ""))
                    p.setdefault("notizen", []).append(n)
                    if p.get("status") in ("neu", "KI bewertet", "freigegeben"):
                        p["status"] = "in Prüfung"
                    speichern(doc)
                return self._json(p)
            if len(t) == 4 and t[:2] == ["api", "punkte"] and t[3] == "ki":
                if not ki.verfuegbar():
                    return self._json({"fehler": "KI nicht eingerichtet: ANTHROPIC_API_KEY fehlt (siehe README)."}, 503)
                with SPERRE:
                    p = finde(laden(), t[2])
                ergebnis = ki.pruefen(p, daten.get("auftrag", ""), bool(daten.get("websuche", True)))
                with SPERRE:
                    doc = laden()
                    p = finde(doc, t[2])
                    p.setdefault("ki", []).append(ergebnis)
                    if p.get("status") in ("neu", "KI bewertet"):
                        p["status"] = "KI bewertet"
                    speichern(doc)
                return self._json(p)
            if t == ["api", "sets"]:
                with SPERRE:
                    doc = laden()
                    s = dict(id=uuid.uuid4().hex[:8], name=daten.get("name", "Auswahl"), ids=daten.get("ids", []), zeit=jetzt())
                    doc.setdefault("sets", []).append(s)
                    speichern(doc)
                return self._json(s, 201)
            if t == ["api", "import"]:
                if "punkte" not in daten:
                    return self._json({"fehler": "keine Punkte"}, 400)
                with SPERRE:
                    speichern(daten)
                return self._json({"ok": True})
        except KeyError:
            return self._json({"fehler": "Punkt nicht gefunden"}, 404)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            return self._json({"fehler": str(e)}, 500)
        self._json({"fehler": "unbekannt"}, 404)

    def do_PUT(self):
        t = self._teile()
        if len(t) == 3 and t[:2] == ["api", "punkte"]:
            daten = self._body()
            with SPERRE:
                doc = laden()
                try:
                    p = finde(doc, t[2])
                except KeyError:
                    return self._json({"fehler": "Punkt nicht gefunden"}, 404)
                for k in ("seite", "bereich", "standort", "typ", "fiktion", "aussage", "fundstelle", "quelle_url", "status", "tags", "screenshot", "screenshot_info"):
                    if k in daten:
                        p[k] = daten[k]
                if "redaktion" in daten:
                    r = daten["redaktion"]
                    p["redaktion"] = None if not r or not r.get("bewertung") else dict(
                        bewertung=r["bewertung"], fazit=r.get("fazit", ""), von=r.get("von", ""), zeit=jetzt())
                speichern(doc)
            return self._json(p)
        self._json({"fehler": "unbekannt"}, 404)

    def do_DELETE(self):
        t = self._teile()
        with SPERRE:
            doc = laden()
            if len(t) == 3 and t[:2] == ["api", "punkte"]:
                doc["punkte"] = [p for p in doc["punkte"] if p["id"] != t[2]]
            elif len(t) == 3 and t[:2] == ["api", "sets"]:
                doc["sets"] = [s for s in doc.get("sets", []) if s["id"] != t[2]]
            elif len(t) == 5 and t[:2] == ["api", "punkte"] and t[3] == "notiz":
                p = finde(doc, t[2])
                p["notizen"] = [n for n in p.get("notizen", []) if n.get("id") != t[4]]
            else:
                return self._json({"fehler": "unbekannt"}, 404)
            speichern(doc)
        self._json({"ok": True})


def main():
    port = int(os.environ.get("PORT", "8080"))
    laden()
    print(f"Faktencheck läuft auf http://localhost:{port}  (Daten: {DATEI}, KI: {'an' if ki.verfuegbar() else 'aus'})")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    if DATEI.exists():
        with SPERRE:
            _doc = laden()
            _neu = seed_ergaenzen(_doc)
            if _neu:
                speichern(_doc)
                print(f"{_neu} Karte(n) aus dem Seed ergänzt (neue Karten oder Screenshots)")
    main()
