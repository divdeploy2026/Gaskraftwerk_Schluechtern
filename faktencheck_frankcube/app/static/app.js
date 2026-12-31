{
const FARBE = {
  "korrekt": "#1E7A3A", "braucht Einordnung": "#B87800", "irreführend": "#D9561A",
  "widersprüchlich": "#7A3E9D", "unbelegt": "#4F6577", "falsch": "#CD281E",
  "nicht prüfbar": "#7E8582", "offen": "#A9AFAB",
};
const BEWERTUNGEN = Object.keys(FARBE).filter(b => b !== "offen");
const STATUS = ["neu", "KI bewertet", "in Prüfung", "freigegeben", "zurückgestellt"];
const RASTER = [
  ["bi", "Hat die BI das so dargestellt?", { "ja": "#CD281E", "teilweise": "#B87800", "nein": "#1E7A3A", "unbekannt": "#7E8582", "nicht zutreffend": "#A9AFAB" }],
  ["eigen", "Früher selbst so dargestellt? (Projektierer, BM, Stadt)", { "deckt sich": "#4F6577", "früher anders": "#7A3E9D", "stützt die Kritik": "#CD281E", "keine": "#A9AFAB", "unbekannt": "#7E8582" }],
  ["wirklichkeit", "Stimmt die „Wirklichkeit“? Relevant?", { "stimmt": "#1E7A3A", "teilweise": "#B87800", "stimmt nicht": "#CD281E", "offen": "#7E8582" }],
  ["argumentation", "Saubere Argumentation?", { "sauber": "#1E7A3A", "einseitig": "#B87800", "Scheinargument": "#CD281E" }],
];
const LS = "faktencheck_frankcube_v1";
const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

let doc = null, status = { server: false, ki: false }, auswahl = new Set(), offenId = null, folienIds = [];
const filter = { q: "", bereich: "", bewertung: "", status: "", seite: "", arg: "" };

// ---------- Datenzugriff: Server oder lokal im Browser
const api = {
  async start() {
    try {
      const r = await fetch("api/status", { cache: "no-store" });
      if (!r.ok) throw 0;
      status = await r.json();
      doc = await (await fetch("api/daten", { cache: "no-store" })).json();
    } catch {
      status = { server: false, ki: false };
      let lokal = null;
      try { lokal = JSON.parse(localStorage.getItem(LS) || "null"); } catch {}
      const seed = await (await fetch("seed.json")).json();
      doc = lokal || seed;
      if (lokal) { // neue Karten aus dem Seed ergänzen, eigene Arbeit bleibt
        const da = new Set(doc.punkte.map(p => p.aussage)), ids = new Set(doc.punkte.map(p => p.id));
        const nachA = Object.fromEntries(doc.punkte.map(p => [p.aussage, p]));
        for (let p of seed.punkte) {
          if (da.has(p.aussage)) { const alt = nachA[p.aussage]; if (p.screenshot && !("screenshot" in alt)) { alt.screenshot = p.screenshot; alt.screenshot_info = p.screenshot_info; } continue; }
          if (ids.has(p.id)) { const nr = Math.max(0, ...doc.punkte.map(q => q.nr)) + 1; p = { ...p, id: "P" + String(nr).padStart(3, "0"), nr }; }
          doc.punkte.push(p); ids.add(p.id);
        }
      }
    }
  },
  lokalSpeichern() { try { localStorage.setItem(LS, JSON.stringify(doc)); } catch {} },
  async punkt(id, felder) {
    if (status.server) return ersetze(await anfrage("PUT", `api/punkte/${id}`, felder));
    const p = finde(id); Object.assign(p, felder);
    if ("redaktion" in felder) p.redaktion = felder.redaktion?.bewertung ? { ...felder.redaktion, zeit: jetzt() } : null;
    this.lokalSpeichern(); return p;
  },
  async notiz(id, autor, text) {
    if (status.server) return ersetze(await anfrage("POST", `api/punkte/${id}/notiz`, { autor, text }));
    const p = finde(id); (p.notizen ||= []).push({ id: Math.random().toString(16).slice(2, 10), zeit: jetzt(), autor, text });
    if (["neu", "KI bewertet", "freigegeben"].includes(p.status)) p.status = "in Prüfung";
    this.lokalSpeichern(); return p;
  },
  async notizLoeschen(id, nid) {
    if (status.server) { await anfrage("DELETE", `api/punkte/${id}/notiz/${nid}`); doc = await (await fetch("api/daten")).json(); return finde(id); }
    const p = finde(id); p.notizen = p.notizen.filter(n => n.id !== nid); this.lokalSpeichern(); return p;
  },
  async ki(id, auftrag, websuche) { return ersetze(await anfrage("POST", `api/punkte/${id}/ki`, { auftrag, websuche })); },
  async neu(felder) {
    if (status.server) { const p = await anfrage("POST", "api/punkte", felder); doc.punkte.push(p); return p; }
    const nr = Math.max(0, ...doc.punkte.map(p => p.nr)) + 1;
    const p = { id: "P" + String(nr).padStart(3, "0"), nr, ki: [], notizen: [], redaktion: null, tags: [], status: "neu", ...felder };
    doc.punkte.push(p); this.lokalSpeichern(); return p;
  },
  async loeschen(id) {
    if (status.server) await anfrage("DELETE", `api/punkte/${id}`);
    doc.punkte = doc.punkte.filter(p => p.id !== id); this.lokalSpeichern();
  },
  async setSpeichern(name, ids) {
    const s = status.server ? await anfrage("POST", "api/sets", { name, ids }) : { id: Math.random().toString(16).slice(2, 10), name, ids, zeit: jetzt() };
    (doc.sets ||= []).push(s); this.lokalSpeichern(); return s;
  },
  async setLoeschen(sid) {
    if (status.server) await anfrage("DELETE", `api/sets/${sid}`);
    doc.sets = (doc.sets || []).filter(s => s.id !== sid); this.lokalSpeichern();
  },
  async importieren(neu) {
    if (status.server) await anfrage("POST", "api/import", neu);
    doc = neu; this.lokalSpeichern();
  },
};
async function anfrage(methode, url, body) {
  const r = await fetch(url, { method: methode, headers: { "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(d.fehler || `Fehler ${r.status}`);
  return d;
}
function ersetze(p) { const i = doc.punkte.findIndex(x => x.id === p.id); if (i >= 0) doc.punkte[i] = p; return p; }
const finde = id => doc.punkte.find(p => p.id === id);
function jetzt() { const d = new Date(), z = n => String(n).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}T${z(d.getHours())}:${z(d.getMinutes())}`; }
const datum = s => { const m = /^(\d{4})-(\d\d)-(\d\d)/.exec(s || ""); return m ? `${m[3]}.${m[2]}.${m[1]}` : ""; };
function verkleinern(datei, max = 1600) { // Bild als Daten-URL, lange Seite höchstens max Pixel
  return new Promise((ok, nein) => { const img = new Image(); img.onload = () => { const s = Math.min(1, max / Math.max(img.width, img.height)); const c = document.createElement("canvas"); c.width = Math.round(img.width * s); c.height = Math.round(img.height * s); c.getContext("2d").drawImage(img, 0, 0, c.width, c.height); ok(c.toDataURL("image/jpeg", 0.85)); URL.revokeObjectURL(img.src); }; img.onerror = nein; img.src = URL.createObjectURL(datei); });
}
function toast(t) { const e = $("toast"); e.textContent = t; e.classList.add("zeigen"); clearTimeout(toast.t); toast.t = setTimeout(() => e.classList.remove("zeigen"), 2600); }

// ---------- Ableitungen
const letzteKi = p => (p.ki && p.ki.length ? p.ki[p.ki.length - 1] : null);
function wirksam(p) {
  if (p.redaktion?.bewertung) return { bewertung: p.redaktion.bewertung, fazit: p.redaktion.fazit || letzteKi(p)?.kurz || "", von: "Redaktion" };
  const k = letzteKi(p);
  return k ? { bewertung: k.bewertung, fazit: k.kurz, von: "KI" } : { bewertung: "offen", fazit: "", von: "" };
}
const raster = p => letzteKi(p)?.raster || null;
const werte = feld => [...new Set(doc.punkte.map(p => p[feld]).filter(Boolean))];

function passt(p) {
  const w = wirksam(p);
  if (filter.bereich && p.bereich !== filter.bereich) return false;
  if (filter.bewertung && w.bewertung !== filter.bewertung) return false;
  if (filter.status && p.status !== filter.status) return false;
  if (filter.seite && p.seite !== filter.seite) return false;
  if (filter.arg && raster(p)?.argumentation?.wert !== filter.arg) return false;
  if (filter.q) {
    const k = letzteKi(p);
    const text = [p.aussage, p.fiktion, p.bereich, p.seite, w.fazit, ...(k?.begruendung || []), ...(p.notizen || []).map(n => n.text)].join(" ").toLowerCase();
    if (!filter.q.toLowerCase().split(/\s+/).every(t => text.includes(t))) return false;
  }
  return true;
}

// ---------- Karteikasten
function optionen(sel, titel, liste, wert) {
  sel.innerHTML = `<option value="">${esc(titel)}</option>` + liste.map(v => `<option${v === wert ? " selected" : ""}>${esc(v)}</option>`).join("");
}
function zeichneFilter() {
  optionen($("f-bereich"), "Alle Bereiche", werte("bereich").sort(), filter.bereich);
  optionen($("f-bewertung"), "Alle Bewertungen", [...BEWERTUNGEN, "offen"], filter.bewertung);
  optionen($("f-status"), "Jeder Status", STATUS, filter.status);
  optionen($("f-seite"), "Alle Seiten", werte("seite"), filter.seite);
  optionen($("f-arg"), "Jede Argumentation", Object.keys(RASTER[3][2]), filter.arg);
  const sets = doc.sets || [];
  $("f-sets").innerHTML = `<option value="">Gespeicherte Auswahl …</option>` + sets.map(s => `<option value="${esc(s.id)}">${esc(s.name)} (${s.ids.length})</option>`).join("") + (sets.length ? `<option value="__del">Gewählte Auswahl löschen …</option>` : "");
}
function zeichneVerteilung() {
  const n = {}; doc.punkte.forEach(p => { const b = wirksam(p).bewertung; n[b] = (n[b] || 0) + 1; });
  $("verteilung").innerHTML = [...BEWERTUNGEN, "offen"].filter(b => n[b]).map(b =>
    `<button style="flex:${n[b]};background:${FARBE[b]}" data-b="${esc(b)}" class="${filter.bewertung && filter.bewertung !== b ? "aus" : ""}" title="${esc(b)}: ${n[b]}">${n[b]}<small>${esc(b)}</small></button>`).join("");
}
function karteHtml(p) {
  const w = wirksam(p), r = raster(p), f = FARBE[w.bewertung] || "#999";
  const punkte = r ? RASTER.map(([k, t, skala]) => { const v = r[k]?.wert; return `<i style="--c:${skala[v] || "#ccc"}" title="${esc(t)}: ${esc(v || "–")}"></i>`; }).join("") : "";
  return `<article class="karte" style="--farbe:${f}" data-id="${esc(p.id)}" tabindex="0">
    <div class="reiter"><span class="nr">${p.nr}</span><span>${esc(p.bereich)} · ${esc(p.seite)}</span>
      <input type="checkbox" class="wahl" aria-label="Punkt ${p.nr} auswählen" ${auswahl.has(p.id) ? "checked" : ""}></div>
    ${p.fiktion ? `<div class="fik">„Fiktion“ laut Seite: ${esc(p.fiktion)}</div>` : ""}
    <div class="aus">${esc(p.aussage)}</div>
    <div class="fuss"><span class="stempel" style="--farbe:${f}">${esc(w.bewertung)}</span><span class="von">${esc(w.von)}</span>
      <span class="status">${esc(p.status || "")}</span><span class="punkte">${punkte}</span></div>
  </article>`;
}
function zeichneKarten() {
  const liste = doc.punkte.filter(passt);
  $("karten").innerHTML = liste.map(karteHtml).join("") || `<p>Keine Punkte für diesen Filter.</p>`;
  $("anzahl").textContent = `${liste.length} von ${doc.punkte.length} Punkten · ${auswahl.size} ausgewählt`;
  $("b-praes").textContent = auswahl.size ? `Auswahl präsentieren (${auswahl.size})` : "Gefilterte präsentieren";
  zeichneVerteilung();
}
function zeichneAlles() {
  $("quelle-text").textContent = `Quelle: ${doc.meta.quelle}. Jede Karte ist eine Aussage der Seite, mit Einschätzung, Prüfraster und Belegen.`;
  $("hinweis-text").textContent = doc.meta.hinweis + " Die Punkte im Kreis zeigen das Prüfraster: BI so dargestellt · früher selbst so dargestellt · stimmt die Wirklichkeit · Argumentation.";
  $("modus").textContent = status.server ? `Server · KI ${status.ki ? "an (" + status.modell + ")" : "aus"}` : "Ohne Server: Änderungen bleiben nur in diesem Browser";
  zeichneFilter(); zeichneKarten();
  if (offenId) zeigeDetail(offenId);
}

// ---------- Detail
function rasterHtml(r, knapp) {
  if (!r) return "<p class='meta'>Noch kein Prüfraster.</p>";
  const zeilen = RASTER.map(([k, titel, skala]) => {
    const z = r[k] || {};
    if (knapp && (!z.wert || z.wert === "nicht zutreffend")) return ""; const rel = k === "wirklichkeit" && z.relevanz ? ` <span class="marke" style="--c:${z.relevanz === "relevant" ? "#4F6577" : "#B87800"}">${esc(z.relevanz)}</span>` : "";
    return `<div class="rz"><b>${esc(titel)}</b><div><span class="marke" style="--c:${skala[z.wert] || "#777"}">${esc(z.wert || "–")}</span>${rel} ${esc(z.text || "")}</div></div>`;
  }).join("");
  const weg = r.weggelassen?.length ? `<div class="rz"><b>Kleingespielt oder weggelassen</b><ul>${r.weggelassen.map(x => `<li>${esc(x)}</li>`).join("")}</ul></div>` : "";
  return `<div class="raster">${zeilen}${weg}</div>`;
}
function kiHtml(k, alt) {
  return `<div class="${alt ? "alt" : ""}">
    <p><span class="stempel" style="--farbe:${FARBE[k.bewertung] || "#777"}">${esc(k.bewertung)}</span>
    <span class="meta"> ${esc(k.art || "")} · ${datum(k.zeit)} · ${esc(k.modell || "")}${k.websuche ? " · mit Websuche" : ""}</span></p>
    ${k.auftrag ? `<p class="meta">Prüfauftrag: ${esc(k.auftrag)}</p>` : ""}
    <p><b>${esc(k.kurz)}</b></p>
    <ul>${(k.begruendung || []).map(x => `<li>${esc(x)}</li>`).join("")}</ul>
    ${k.belege?.length ? `<h4>Belege</h4><ul class="meta">${k.belege.map(x => `<li>${verlinke(x)}</li>`).join("")}</ul>` : ""}
    ${k.fragen?.length ? `<h4>Offene Fragen</h4><ul>${k.fragen.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}
  </div>`;
}
const verlinke = t => esc(t).replace(/https?:\/\/[^\s)]+/g, u => `<a href="${u}" target="_blank" rel="noopener">${u}</a>`);

function zeigeDetail(id) {
  const p = finde(id); if (!p) return;
  offenId = id; $("detail").hidden = false;
  const w = wirksam(p), k = letzteKi(p), f = FARBE[w.bewertung] || "#999";
  $("d-titel").textContent = `Punkt ${p.nr} · ${p.bereich}`;
  const r = p.redaktion || {};
  $("d-inhalt").innerHTML = `
    <p class="meta">${esc(p.seite)} · ${esc(p.standort || "")} · ${esc(p.typ || "")} · <a href="${esc(p.quelle_url || "#")}" target="_blank" rel="noopener">${esc(p.quelle_url || "")}</a></p>
    ${p.screenshot ? `<figure class="screen"><img src="${esc(p.screenshot)}" alt="Screenshot der Aussage auf frankcube.de" id="d-screen"><figcaption>${esc(p.screenshot_info || "Screenshot")} · zum Vergrößern anklicken</figcaption></figure>` : `<p class="meta">Noch kein Screenshot.</p>`}
    <div class="knopfreihe klein"><label class="datei">Eigenen Screenshot einsetzen<input type="file" id="d-screen-datei" accept="image/*" hidden></label>${p.screenshot ? `<button id="d-screen-weg">Screenshot entfernen</button>` : ""}</div>
    ${p.fiktion ? `<p class="meta"><b>Von der Seite als „Fiktion“ bezeichnet:</b> ${esc(p.fiktion)}</p>` : ""}
    <div class="zitat" style="--farbe:${f}">${esc(p.aussage)}</div>
    <p><span class="stempel gross" style="--farbe:${f}">${esc(w.bewertung)}</span> <span class="von">${esc(w.von)}</span></p>
    <p><b>${esc(w.fazit)}</b></p>

    <div class="kasten"><h3>Prüfraster</h3>${rasterHtml(raster(p))}</div>

    <div class="kasten"><h3>Einschätzung der KI</h3>
      ${k ? kiHtml(k, false) : "<p>Noch keine KI-Einschätzung.</p>"}
      ${p.ki?.length > 1 ? `<details><summary>Frühere Einschätzungen (${p.ki.length - 1})</summary>${p.ki.slice(0, -1).reverse().map(x => kiHtml(x, true)).join("<hr>")}</details>` : ""}
    </div>

    <div class="kasten"><h3>Ergänzungen und Notizen der Redaktion</h3>
      ${(p.notizen || []).map(n => `<div class="notiz"><div class="t">${esc(n.text)}<br><small>${datum(n.zeit)}${n.autor ? " · " + esc(n.autor) : ""}</small></div><button data-notiz="${esc(n.id)}" aria-label="Notiz löschen">Löschen</button></div>`).join("") || "<p class='meta'>Noch keine Notizen.</p>"}
      <div class="formzeile"><input id="n-autor" type="text" placeholder="Name (optional)" aria-label="Name"></div>
      <textarea id="n-text" rows="3" placeholder="Ergänzung, Gegenbeleg, Quelle, Hinweis für die nächste Prüfung …" aria-label="Notiz"></textarea>
      <div class="knopfreihe"><button id="n-speichern">Notiz hinzufügen</button></div>
    </div>

    <div class="kasten"><h3>Erneut prüfen lassen</h3>
      <p class="meta">Die KI bekommt Aussage, bisherige Einschätzungen, alle Notizen und deinen Prüfauftrag. ${status.ki ? "" : "Hier ist keine KI eingerichtet: Kopiere den Prüfauftrag und gib ihn Claude im Projekt."}</p>
      <textarea id="k-auftrag" rows="3" placeholder="z. B. „Prüfe den Bodenrichtwert für das Gewerbegebiet Landwehr“ oder „Berücksichtige die Notiz vom …“" aria-label="Prüfauftrag"></textarea>
      <div class="knopfreihe">
        ${status.ki ? `<label class="schalter"><input type="checkbox" id="k-web" checked> mit Websuche</label><button id="k-start" class="haupt">KI-Prüfung starten</button>` : ""}
        <button id="k-kopie">Prüfauftrag kopieren</button>
      </div>
      <p id="k-meldung" class="meldung"></p>
    </div>

    <div class="kasten"><h3>Bewertung der Redaktion</h3>
      <div class="formzeile">
        <select id="r-bew" aria-label="Bewertung"><option value="">noch keine (KI-Bewertung gilt)</option>${BEWERTUNGEN.map(b => `<option${b === r.bewertung ? " selected" : ""}>${b}</option>`).join("")}</select>
        <select id="r-status" aria-label="Status">${STATUS.map(s => `<option${s === p.status ? " selected" : ""}>${s}</option>`).join("")}</select>
        <input id="r-von" type="text" placeholder="Geprüft von" value="${esc(r.von || "")}" aria-label="Geprüft von">
      </div>
      <textarea id="r-fazit" rows="3" placeholder="Fazit für Präsentation und Veröffentlichung (leer: Kurzfazit der KI)" aria-label="Fazit">${esc(r.fazit || "")}</textarea>
      <div class="knopfreihe"><button id="r-speichern" class="haupt">Speichern</button>
        <label class="schalter"><input type="checkbox" class="d-wahl" ${auswahl.has(p.id) ? "checked" : ""}> für Präsentation ausgewählt</label></div>
      ${r.zeit ? `<p class="meta">Zuletzt gesetzt ${datum(r.zeit)}${r.von ? " von " + esc(r.von) : ""}</p>` : ""}
    </div>

    <details class="kasten"><summary>Punkt bearbeiten oder löschen</summary>
      <div class="formzeile">
        <input id="e-bereich" type="text" value="${esc(p.bereich)}" aria-label="Bereich">
        <input id="e-seite" type="text" value="${esc(p.seite)}" aria-label="Seite">
        <input id="e-url" type="text" value="${esc(p.quelle_url || "")}" aria-label="Adresse">
      </div>
      <textarea id="e-fiktion" rows="2" placeholder="Als „Fiktion“ bezeichnete Kritik (falls vorhanden)" aria-label="Fiktion">${esc(p.fiktion || "")}</textarea>
      <textarea id="e-aussage" rows="3" aria-label="Aussage">${esc(p.aussage)}</textarea>
      <div class="knopfreihe"><button id="e-speichern">Änderungen speichern</button><button id="e-loeschen" class="fehler">Punkt löschen</button></div>
    </details>`;
}
function pruefauftragText(p, auftrag) {
  const k = letzteKi(p);
  return [`Bitte prüfe im Faktencheck frankcube.de Punkt ${p.nr} (${p.bereich}, Seite ${p.seite}) erneut und fülle das Prüfraster aus.`,
    p.fiktion ? `Als „Fiktion“ bezeichnet: ${p.fiktion}` : "", `Aussage: ${p.aussage}`,
    k ? `Bisherige Einschätzung (${k.bewertung}): ${k.kurz}` : "",
    (p.notizen || []).length ? "Notizen der Redaktion:\n" + p.notizen.map(n => "- " + n.text).join("\n") : "",
    `Prüfauftrag: ${auftrag || "Neu bewerten unter Berücksichtigung der Notizen."}`].filter(Boolean).join("\n\n");
}
async function kopiere(text, wo) {
  try { await navigator.clipboard.writeText(text); toast("Kopiert"); }
  catch { if (wo) { wo.value = text; wo.select(); } toast("Kopieren nicht erlaubt: Text ist markiert"); }
}

// ---------- Präsentation
function praesentieren(ids) {
  folienIds = ids;
  if (!ids.length) return toast("Keine Punkte ausgewählt");
  $("praes").hidden = false; zeichneFolien(); geheZu(0);
}
function kopf(p, extra) {
  return `<div class="fk"><span class="z1"><span class="rot">GASKRAFTWERK</span> SCHLÜCHTERN</span><span class="bereich">${esc(p.bereich)}</span><span class="nr">${extra || ""}Punkt ${p.nr}</span></div>`;
}
function screenFolieHtml(p, i) {
  return `<section class="folie screen-folie" data-karte="${i}">
    ${kopf(p, "Original · ")}
    <div class="fik">So steht es auf frankcube.de${p.fiktion ? ` · dort als „Fiktion“ bezeichnet: ${esc(p.fiktion)}` : ""}</div>
    <div class="screen-gross"><img src="${esc(p.screenshot)}" alt="Screenshot der Aussage auf frankcube.de"></div>
    <div class="quelle-fuss">${esc(p.screenshot_info || "")} · Markierung: BI Lebenswertes Schlüchtern</div>
  </section>`;
}
function folieHtml(p, i) {
  const w = wirksam(p), k = letzteKi(p) || {}, f = FARBE[w.bewertung] || "#999", r = raster(p);
  const mitBelege = $("p-belege").checked, mitRaster = $("p-raster").checked;
  const begr = `<h4>Begründung</h4><ul>${(k.begruendung || []).slice(0, 5).map(x => `<li>${esc(x)}</li>`).join("")}</ul>
        ${mitBelege && k.belege?.length ? `<h4>Belege</h4><ul class="belege">${k.belege.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}`;
  const fuss = `<div class="quelle-fuss">Faktencheck der BI Lebenswertes Schlüchtern · Quelle: ${esc(doc.meta.quelle)} · Bewertung: ${esc(w.von)}${p.redaktion?.zeit ? ", " + datum(p.redaktion.zeit) : ""}</div>`;
  if (p.screenshot) return `<section class="folie" data-karte="${i}">
    ${kopf(p)}
    <div class="zwei">
      <div class="links">
        <img class="screen-klein" src="${esc(p.screenshot)}" alt="Screenshot der Aussage auf frankcube.de">
        ${p.fiktion ? `<div class="fik">Dort als „Fiktion“ bezeichnet: ${esc(p.fiktion)}</div>` : ""}
        <div class="zitat klein" style="--farbe:${f}">${esc(p.aussage)}</div>
      </div>
      <div class="rechts">
        <div class="bewertung-kopf">Bewertung der Redaktion</div>
        <div><span class="stempel gross" style="--farbe:${f}">${esc(w.bewertung)}</span></div>
        <div class="fazit">${esc(w.fazit)}</div>
        ${begr}
        ${mitRaster && r ? `<h4>Prüfraster</h4>${rasterHtml(r, true)}` : ""}
      </div>
    </div>
    ${fuss}
  </section>`;
  return `<section class="folie" data-karte="${i}">
    ${kopf(p)}
    ${p.fiktion ? `<div class="fik">Auf frankcube.de als „Fiktion“ bezeichnet: ${esc(p.fiktion)}</div>` : `<div class="fik">frankcube.de, Seite ${esc(p.seite)}</div>`}
    <div class="zitat" style="--farbe:${f}">${esc(p.aussage)}</div>
    <div><span class="stempel gross" style="--farbe:${f}">${esc(w.bewertung)}</span></div>
    <div class="fazit">${esc(w.fazit)}</div>
    <div class="spalten">
      <div>${begr}</div>
      <div>${mitRaster && r ? `<h4>Prüfraster</h4>${rasterHtml(r, true)}` : ""}</div>
    </div>
    ${fuss}
  </section>`;
}
function zeichneFolien() {
  const liste = folienIds.map(finde).filter(Boolean);
  const mitScreen = $("p-screen").checked;
  let n = 1; const start = liste.map(p => { const s = n; n += (mitScreen && p.screenshot) ? 2 : 1; return s; });
  const ueber = `<section class="folie" data-karte="0"><div class="fk"><span class="z1"><span class="rot">GASKRAFTWERK</span> SCHLÜCHTERN</span><span class="bereich">Faktencheck frankcube.de: ${liste.length} Aussagen</span></div>
    <div class="uebersicht">${liste.map((p, i) => { const w = wirksam(p); return `<button data-folie="${start[i]}" style="--farbe:${FARBE[w.bewertung]}"><span class="stempel" style="--farbe:${FARBE[w.bewertung]}">${esc(w.bewertung)}</span><b>${p.nr}. ${esc(p.bereich)}</b><span>${esc(p.aussage)}</span></button>`; }).join("")}</div>
    <div class="quelle-fuss">Faktencheck der BI Lebenswertes Schlüchtern · ${esc(doc.meta.quelle)}</div></section>`;
  $("p-folien").innerHTML = ueber + liste.map((p, i) => ((mitScreen && p.screenshot) ? screenFolieHtml(p, i + 1) : "") + folieHtml(p, i + 1)).join("");
}
let folie = 0;
function geheZu(i) {
  const f = $("p-folien").children; folie = Math.max(0, Math.min(f.length - 1, i));
  f[folie]?.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", inline: "start", block: "nearest" });
  zahl();
}
function zahl() {
  const f = $("p-folien").children, karte = +(f[folie]?.dataset.karte || 0), n = folienIds.length;
  $("p-zahl").textContent = karte === 0 ? `Übersicht · ${n} Karten` : `Karte ${karte} / ${n}${f[folie].classList.contains("screen-folie") ? " · Original" : ""}`;
}

// ---------- Export
function markdown() {
  const z = [`# ${doc.meta.titel}`, "", doc.meta.quelle, "", `Stand: ${datum(jetzt())}`, ""];
  for (const p of doc.punkte) {
    const w = wirksam(p), k = letzteKi(p), r = raster(p);
    z.push(`## ${p.nr}. ${p.bereich} (${p.seite})`, "");
    if (p.fiktion) z.push(`*Als Fiktion bezeichnet:* ${p.fiktion}`, "");
    z.push(`> ${p.aussage}`, "", `**Bewertung (${w.von}): ${w.bewertung}.** ${w.fazit}`, "");
    if (k) z.push(...(k.begruendung || []).map(x => `- ${x}`));
    if (r) { z.push("", "Prüfraster:"); RASTER.forEach(([key, t]) => r[key] && z.push(`- ${t} **${r[key].wert}**${r[key].relevanz ? " (" + r[key].relevanz + ")" : ""}: ${r[key].text || ""}`)); if (r.weggelassen?.length) z.push(`- Kleingespielt/weggelassen: ${r.weggelassen.join("; ")}`); }
    if (k?.belege?.length) z.push("", "Belege:", ...k.belege.map(x => `- ${x}`));
    if (p.notizen?.length) z.push("", "Notizen:", ...p.notizen.map(n => `- ${n.text}`));
    z.push("", `Status: ${p.status}`, "");
  }
  return z.join("\n");
}
function herunterladen(name, text, typ) {
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: typ })); a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  $("export-meldung").textContent = "Falls kein Download startet: Text unten markieren und kopieren.";
  $("export-text").value = text;
}

// ---------- Ansichten
function zeigeAnsicht(v) {
  $("v-karten").hidden = v !== "karten"; $("v-export").hidden = v !== "export";
  $("tab-karten").classList.toggle("an", v === "karten"); $("tab-export").classList.toggle("an", v === "export");
}
function vonHash() {
  const h = location.hash.slice(1);
  if (/^P\d+$/.test(h) && finde(h)) { zeigeAnsicht("karten"); zeigeDetail(h); }
  else zeigeAnsicht(h === "export" ? "export" : "karten");
}

// ---------- Ereignisse
function binde() {
  document.querySelectorAll(".tab").forEach(b => b.addEventListener("click", () => { location.hash = b.dataset.view === "export" ? "export" : "karten"; }));
  addEventListener("hashchange", vonHash);
  $("f-suche").addEventListener("input", e => { filter.q = e.target.value; zeichneKarten(); });
  [["f-bereich", "bereich"], ["f-bewertung", "bewertung"], ["f-status", "status"], ["f-seite", "seite"], ["f-arg", "arg"]].forEach(([id, k]) =>
    $(id).addEventListener("change", e => { filter[k] = e.target.value; zeichneKarten(); }));
  $("verteilung").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; filter.bewertung = filter.bewertung === b.dataset.b ? "" : b.dataset.b; zeichneFilter(); zeichneKarten(); });
  $("karten").addEventListener("click", e => {
    const k = e.target.closest(".karte"); if (!k) return;
    if (e.target.classList.contains("wahl")) { e.target.checked ? auswahl.add(k.dataset.id) : auswahl.delete(k.dataset.id); zeichneKarten(); return; }
    location.hash = k.dataset.id;
  });
  $("karten").addEventListener("keydown", e => { const k = e.target.closest(".karte"); if (k && e.key === "Enter" && e.target === k) location.hash = k.dataset.id; });
  $("b-alle").addEventListener("click", () => { doc.punkte.filter(passt).forEach(p => auswahl.add(p.id)); zeichneKarten(); });
  $("b-keine").addEventListener("click", () => { auswahl.clear(); zeichneKarten(); });
  $("b-praes").addEventListener("click", () => praesentieren(auswahl.size ? doc.punkte.filter(p => auswahl.has(p.id)).map(p => p.id) : doc.punkte.filter(passt).map(p => p.id)));
  $("b-set-speichern").addEventListener("click", async () => {
    if (!auswahl.size) return toast("Erst Karten auswählen");
    const name = window.prompt ? (() => { try { return prompt("Name der Auswahl:", "Auswahl " + datum(jetzt())); } catch { return null; } })() : null;
    await api.setSpeichern(name || "Auswahl " + datum(jetzt()) + " (" + auswahl.size + ")", [...auswahl]); zeichneFilter(); toast("Auswahl gespeichert");
  });
  $("f-sets").addEventListener("change", async e => {
    const v = e.target.value;
    if (v === "__del") { const s = (doc.sets || []).find(s => s.ids.length === auswahl.size && s.ids.every(i => auswahl.has(i))); if (s) { await api.setLoeschen(s.id); toast("Auswahl gelöscht"); } else toast("Erst die Auswahl laden, die gelöscht werden soll"); zeichneFilter(); return; }
    const s = (doc.sets || []).find(s => s.id === v); if (s) { auswahl = new Set(s.ids); zeichneKarten(); toast(`${s.name} geladen`); }
  });
  $("b-neu").addEventListener("click", async () => { const p = await api.neu({ seite: "Ergänzung", bereich: "Sonstiges", aussage: "Neue Aussage – bitte im Detail unter „Punkt bearbeiten“ eintragen", standort: "Schlüchtern", typ: "Behauptung" }); zeichneAlles(); location.hash = p.id; });

  // Detail
  const schliessen = () => { offenId = null; $("detail").hidden = true; history.replaceState(null, "", "#karten"); };
  $("d-zu").addEventListener("click", schliessen);
  $("detail").addEventListener("click", e => { if (e.target.id === "detail") schliessen(); });
  const blaettern = d => { const l = doc.punkte.filter(passt); const i = l.findIndex(p => p.id === offenId); const n = l[(i + d + l.length) % l.length]; if (n) location.hash = n.id; };
  $("d-inhalt").addEventListener("change", async e => {
    if (e.target.id !== "d-screen-datei" || !e.target.files[0]) return;
    const p = finde(offenId), datei = e.target.files[0];
    const url = await verkleinern(datei);
    try { await api.punkt(p.id, { screenshot: url, screenshot_info: `Eigener Screenshot (${datei.name}), eingesetzt ${datum(jetzt())}` }); toast("Screenshot eingesetzt"); zeigeDetail(p.id); }
    catch (err) { toast(err.message); }
  });
  $("d-zurueck").addEventListener("click", () => blaettern(-1)); $("d-vor").addEventListener("click", () => blaettern(1));
  $("d-inhalt").addEventListener("click", async e => {
    const p = finde(offenId); if (!p) return;
    const t = e.target;
    try {
      if (t.id === "n-speichern") { const text = $("n-text").value.trim(); if (!text) return; await api.notiz(p.id, $("n-autor").value.trim(), text); toast("Notiz gespeichert"); zeichneKarten(); zeigeDetail(p.id); }
      if (t.id === "d-screen") t.closest("figure").classList.toggle("gross");
      if (t.id === "d-screen-weg") { await api.punkt(p.id, { screenshot: null, screenshot_info: null }); toast("Screenshot entfernt"); zeigeDetail(p.id); }
      if (t.dataset.notiz) { await api.notizLoeschen(p.id, t.dataset.notiz); zeichneKarten(); zeigeDetail(p.id); }
      if (t.id === "r-speichern") { await api.punkt(p.id, { status: $("r-status").value, redaktion: { bewertung: $("r-bew").value, fazit: $("r-fazit").value.trim(), von: $("r-von").value.trim() } }); toast("Bewertung gespeichert"); zeichneKarten(); zeigeDetail(p.id); }
      if (t.classList.contains("d-wahl")) { t.checked ? auswahl.add(p.id) : auswahl.delete(p.id); zeichneKarten(); }
      if (t.id === "k-kopie") kopiere(pruefauftragText(p, $("k-auftrag").value.trim()), $("k-auftrag"));
      if (t.id === "k-start") {
        t.disabled = true; $("k-meldung").className = "meldung"; $("k-meldung").textContent = "KI prüft … das kann ein bis drei Minuten dauern.";
        await api.ki(p.id, $("k-auftrag").value.trim(), $("k-web")?.checked); toast("Neue KI-Einschätzung"); zeichneKarten(); zeigeDetail(p.id);
      }
      if (t.id === "e-speichern") { await api.punkt(p.id, { bereich: $("e-bereich").value.trim(), seite: $("e-seite").value.trim(), quelle_url: $("e-url").value.trim(), fiktion: $("e-fiktion").value.trim() || null, aussage: $("e-aussage").value.trim() }); toast("Gespeichert"); zeichneAlles(); }
      if (t.id === "e-loeschen") { if (t.dataset.sicher) { await api.loeschen(p.id); schliessen(); zeichneAlles(); toast("Punkt gelöscht"); } else { t.dataset.sicher = 1; t.textContent = "Wirklich löschen?"; } }
    } catch (err) { const m = $("k-meldung"); if (m) { m.className = "meldung fehler"; m.textContent = err.message; } toast(err.message); const b = $("k-start"); if (b) b.disabled = false; }
  });

  // Präsentation
  $("p-zu").addEventListener("click", () => { $("praes").hidden = true; });
  $("p-vor").addEventListener("click", () => geheZu(folie + 1)); $("p-zurueck").addEventListener("click", () => geheZu(folie - 1));
  $("p-folien").addEventListener("click", e => { const b = e.target.closest("[data-folie]"); if (b) geheZu(+b.dataset.folie); });
  $("p-folien").addEventListener("scroll", () => { clearTimeout(geheZu.t); geheZu.t = setTimeout(() => { const w = $("p-folien").clientWidth; const i = Math.round($("p-folien").scrollLeft / w); if (i !== folie) { folie = i; zahl(); } }, 120); });
  ["p-belege", "p-raster", "p-screen"].forEach(id => $(id).addEventListener("change", () => { const f = folie; zeichneFolien(); geheZu(f); }));
  $("p-druck").addEventListener("click", () => { try { window.print(); } catch { toast("Drucken ist hier nicht möglich. In der Docker-Fassung geht es."); } });
  addEventListener("keydown", e => {
    if (!$("praes").hidden) { if (e.key === "ArrowRight" || e.key === "PageDown" || e.key === " ") { e.preventDefault(); geheZu(folie + 1); } if (e.key === "ArrowLeft" || e.key === "PageUp") { e.preventDefault(); geheZu(folie - 1); } if (e.key === "Escape") $("praes").hidden = true; if (e.key === "Home") geheZu(0); return; }
    if (!$("detail").hidden && e.key === "Escape") schliessen();
  });

  // Export
  $("b-md-kopie").addEventListener("click", () => { const t = markdown(); $("export-text").value = t; kopiere(t, $("export-text")); });
  $("b-json-kopie").addEventListener("click", () => { const t = JSON.stringify(doc, null, 1); $("export-text").value = t; kopiere(t, $("export-text")); });
  $("b-md-laden").addEventListener("click", () => herunterladen("faktencheck_frankcube.md", markdown(), "text/markdown"));
  $("b-json-laden").addEventListener("click", () => herunterladen("faktencheck_frankcube.json", JSON.stringify(doc, null, 1), "application/json"));
  $("i-import").addEventListener("change", async e => {
    const f = e.target.files[0]; if (!f) return;
    try { const neu = JSON.parse(await f.text()); if (!Array.isArray(neu.punkte)) throw new Error("Keine Punkte in der Datei"); await api.importieren(neu); zeichneAlles(); $("export-meldung").textContent = `${neu.punkte.length} Punkte eingelesen.`; }
    catch (err) { $("export-meldung").textContent = "Fehler: " + err.message; }
  });
}

api.start().then(() => { binde(); zeichneAlles(); vonHash(); }).catch(err => { document.querySelector("main").innerHTML = `<p class="fehler">Daten konnten nicht geladen werden: ${esc(err.message)}</p>`; });
}
