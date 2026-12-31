#!/usr/bin/env python3
"""Erzeugt daten/behauptungen_seed.json: alle Behauptungen von frankcube.de
(Abzug 30.12.2026) mit der KI-Ersteinschätzung.

Die Ersteinschätzung wurde am 30.12.2026 von Claude im Projekt
„SocialMedia BI Schluechtern" erstellt, auf Grundlage der Quellen im
Projektordner (quellen/). Sie ist eine Arbeitsgrundlage, kein Ergebnis:
Jeder Punkt muss redaktionell geprüft und freigegeben werden.
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from raster_seed import raster  # noqa: E402

ZEIT = "2026-12-30T23:00:00+01:00"
MODELL = "Claude Opus 5.5 (Ersteinschätzung im Projekt)"

# Kurzformen der Quellen
AB40 = "Amtsblatt 40/2026, S. 20–23 (Stavo 07.09.2026, Beschlusspunkte 1–10)"
AB50 = "Amtsblatt 50/2026, S. 2–5 (HFA 03.12.2026, geänderter Beschlusstext Grundstücksverkauf) und S. 13 (Stavo 14.12.2026: Vorlage zurückgezogen, neu am 25.01.2027)"
SB = "Schaubilder des Projektierers, „Frag doch mal die Stadt“, KuBe 27.09.2026 (Fotos der BI, quellen/roitman_schaubilder_2026_09_27/)"
ANZ = "Anzeige der Stadt im BWWB 19.09.2026 „Der Anfang ist gemacht“ (Fragen und Antworten, quellen/stadt_anzeige_2026_09_19/)"
GNZ0826 = "GNZ 26.08.2026 „750 Mio. Kraftwerk“"
GNZ1216 = "GNZ 16.12.2026 „Investor hält an Birstein fest“ (indirekte Rede, kaum wörtliche Zitate)"
EM = "Energie & Management 28.08.2026"
PM0902 = "PM Stadt 02.09.2026 „Win-Win-Situation“"
REDE = "Redemanuskript BM Möller, Stavo 07.09.2026 (ob wörtlich gehalten, unbelegt)"
PP = "Positionspapier der BI, Stand 11.11.2026"
DESTATIS = "Destatis, Pressemitteilung Nr. 073 vom 06.03.2026: https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/03/PD26_073_43312.html"
KURORT = "Hessische Verordnung über die Anerkennung von Kurorten (RP Kassel), § 3: https://rp-kassel.hessen.de/sites/rp-kassel.hessen.de/files/2022-06/rechtsverordnung_0_1.pdf"
FC = "frankcube.de, Abzug 30.12.2026"

PUNKTE = []


def p(seite, bereich, aussage, bewertung, kurz, begruendung, belege=(), fragen=(),
      fiktion=None, standort="Schlüchtern", typ="Behauptung", fundstelle=None):
    PUNKTE.append(dict(
        seite=seite, bereich=bereich, standort=standort, typ=typ,
        fiktion=fiktion, aussage=aussage, fundstelle=fundstelle or seite,
        ki=[dict(zeit=ZEIT, modell=MODELL, art="Ersteinschätzung",
                 bewertung=bewertung, kurz=kurz, begruendung=list(begruendung),
                 belege=list(belege), fragen=list(fragen))],
    ))


# ---------------------------------------------------------------- Start
p("Start", "Klima & Energie",
  "„Unser Konzept ist die beste Lösung für die Umwelt, die heute machbar ist: weniger CO₂ und weniger Schadstoffe als Strom aus dem Netz.“",
  "irreführend",
  "Werturteil, keine prüfbare Tatsache. Der Vergleich setzt voraus, dass das Rechenzentrum in Birstein gebaut werden muss, und vergleicht nur mit einem Netzanschluss, der laut Seite gar nicht verfügbar ist.",
  ["„Beste Lösung“ ist eine Bewertung des Vorhabenträgers in eigener Sache.",
   "Verglichen wird ein künftiges Konzept (60 % Wind, 35 % Gas) mit dem Netzmix 2025. Das Netz wird in den 15 Jahren Laufzeit sauberer, das Kraftwerk nicht, solange es Erdgas nutzt.",
   "Die Alternative „kein Kraftwerk in Schlüchtern“ kommt im Vergleich nicht vor. Für Schlüchtern ist das die Vergleichsgröße: 188.000 t CO₂ pro Jahr zusätzlich vor Ort (Angabe der Planer laut Anzeige der Stadt 19.09.2026).",
   "„Weniger Schadstoffe als Strom aus dem Netz“: Die Schadstoffe des Netzstroms entstehen woanders, die des Kraftwerks in Schlüchtern."],
  [ANZ, DESTATIS, PP],
  ["Liegt eine vollständige CO₂- und Schadstoffbilanz mit Annahmen vor?"],
  standort="beide", typ="Werturteil")

p("Start", "Klima & Energie",
  "„Der feste Netzanschluss kommt erst in rund 15 Jahren.“",
  "unbelegt",
  "Keine Quelle genannt. Die 15 Jahre decken sich auffällig mit der Laufzeit in der Planungsrechnung (15 Jahre AfA und Finanzierung).",
  ["Weder Netzbetreiber noch Bundesnetzagentur werden zitiert.",
   "Schaubild 3 vom 27.09.2026 nennt „Laufzeit 15 Jahre – Nutzungsdauer, AfA und Finanzierungslaufzeit“. Die Zahl ist also auch eine Annahme der Wirtschaftlichkeitsrechnung.",
   "Stadt und BM sprachen im August/September 2026 von mindestens 30 Jahren Betrieb (GNZ 26.08.2026, PM 02.09.2026). Das passt nicht zu einer Brücke von 15 Jahren."],
  [SB + ", Schaubild 3", GNZ0826, PM0902, GNZ1216],
  ["Welcher Netzbetreiber hat welchen Anschlusstermin genannt? Schriftlich?"], standort="beide", typ="Zahl")

p("Start", "Klima & Energie",
  "„Das deutsche Netz war 2025 zu rund 41 % konventionell, davon rund 22 % Kohle.“",
  "korrekt",
  "Stimmt mit Destatis überein: 41,4 % konventionell, 22,1 % Kohle, 58,6 % erneuerbar (eingespeister Strom 2025).",
  ["Destatis PM 073 vom 06.03.2026: konventionell 41,4 %, Kohle 22,1 %, Erdgas 16,1 %, erneuerbar 58,6 %.",
   "Einordnung: Das ist ein Jahreswert für 2025. Für eine Anlage, die ab etwa 2030 laufen soll, ist der künftige Netzmix maßgeblich, und der Kohleausstieg ist bis spätestens 2038 gesetzlich festgelegt."],
  [DESTATIS], standort="beide", typ="Zahl")

p("Start", "Klima & Energie",
  "„Unser Konzept: Rund 60 % Windkraft der Region, 5 % Windstrom, der sonst abgeregelt würde, höchstens 35 % Erdgas. Kohlestrom: null.“",
  "braucht Einordnung",
  "Planwert, vertraglich nur für Birstein (Gasobergrenze) behauptet. Für Schlüchtern gibt es keine Bindung. Frühere Angaben lauteten anders.",
  ["Am 19.09.2026 hieß es: 60 % Erneuerbare, das Kraftwerk zu 80 % aus Brennstoffzellen, die Gasmotoren nur „circa 23 Tage pro Jahr“. Jetzt: Kraftwerk insgesamt höchstens 35 % des Strombedarfs.",
   "Woher die „60 % Windkraft der Region“ kommen (welche Anlagen, welche Verträge), ist nicht belegt. Windkraft „der Region“ fließt ohnehin ins Netz; ein Rechenzentrum mit Netzanschluss könnte sie ebenso nutzen.",
   "„Kohlestrom: null“ gilt nur, wenn kein Netzstrom bezogen wird. Gleichzeitig heißt es, das Rechenzentrum könne Strom aus dem Netz aufnehmen. Netzstrom enthält 2025 rund 22 % Kohle."],
  [ANZ, FC + ", Rechenzentrum_Birstein (Gasobergrenze im städtebaulichen Vertrag)"],
  ["Ist die 35-%-Grenze auch für Schlüchtern vertraglich vorgesehen?", "Welche Windparks liefern die 60 %?"], standort="beide", typ="Zahl")

p("Start", "Klima & Energie",
  "„Darum ist der Erdgasanteil auf höchstens 35 % begrenzt, und darum ist das Kraftwerk eine Brücke und keine Dauerlösung.“",
  "widersprüchlich",
  "Widerspricht der Darstellung von Stadt und BM (Betrieb mindestens 30 Jahre, Gewerbesteuer 30 Jahre gesichert, Fernwärmenetz). Als Brücke für 15 Jahre fehlt die Grundlage für ein Fernwärmenetz.",
  ["GNZ 26.08.2026: Betrieb „mindestens 30 Jahre“. PM Stadt 02.09.2026: Gewerbesteuer „für 30 Jahre sichergestellt“.",
   "Schaubild 3 (27.09.2026) und GNZ 16.12.2026: 15 Jahre bzw. Abschalten in 15 bis 20 Jahren.",
   "Wer eine Brücke baut, kann keine dauerhaften Einnahmen und keine dauerhafte Wärmequelle versprechen. Das betrifft die Versprechen der Stadt."],
  [GNZ0826, PM0902, SB + ", Schaubild 3", GNZ1216], standort="beide")

p("Start", "Luft & Gesundheit",
  "„Eine Anlage, die der Gesundheit von Menschen schadet, darf in Deutschland nicht gebaut werden. Geprüft wird, bevor gebaut wird.“",
  "braucht Einordnung",
  "Rechtlich im Kern richtig (BImSchG: keine schädlichen Umwelteinwirkungen). Aber Genehmigung heißt: Grenzwerte eingehalten, nicht „keine Belastung“. Und geprüft ist bisher nichts.",
  ["§ 5 und § 6 BImSchG: Genehmigung nur, wenn schädliche Umwelteinwirkungen nicht hervorgerufen werden können. Maßstab sind Grenz- und Richtwerte (TA Luft, TA Lärm, 44. BImSchV).",
   "Unterhalb der Grenzwerte gibt es trotzdem zusätzliche Belastung, etwa Stickoxide, Lärm und Verkehr in der Bauphase.",
   "Gutachten liegen laut Seite selbst noch nicht vor."],
  ["BImSchG §§ 5, 6 (gesetze-im-internet.de)", FC + ", Faktencheck „Selbst nachprüfen“"], standort="beide")

# ---------------------------------------------------------------- Kraftwerk Schlüchtern
p("Kraftwerk Schlüchtern", "Betrieb & Laufzeit",
  "„Das Kraftwerk läuft nicht rund um die Uhr. Es läuft nur, wenn Windkraft, Solarstrom und Batteriespeicher nicht ausreichen. Nach heutiger Planung sind das etwa 35 % des Jahres.“",
  "widersprüchlich",
  "Widerspricht den eigenen Schaubildern vom 27.09.2026 und der Anzeige der Stadt vom 19.09.2026. Brennstoffzellen sind Dauerläufer; nach den Wärmezahlen laufen sie rund zwei Drittel des Jahres.",
  ["Anzeige 19.09.2026: Brennstoffzellen liefern 80 % der Energie, nur die Gasmotoren laufen „circa 23 Tage pro Jahr“; Drei-Schicht-Betrieb, weil das Kraftwerk „permanent betreut“ werden muss.",
   "Schaubild 2: Brennstoffzellen „gleichmäßiger, kontinuierlicher Wärmestrom“, ca. 220–240 GWh Wärme pro Jahr bei 38–42 MW. Rechnung: 230 GWh ÷ 40 MW ≈ 5.750 Stunden ≈ 66 % des Jahres.",
   "Hochtemperatur-Brennstoffzellen (Bloom, SOFC) sind für den Dauerbetrieb gebaut und werden nicht täglich an- und abgefahren.",
   "Mögliche Auflösung: 35 % bezieht sich auf den Anteil am Strombedarf des Rechenzentrums, nicht auf die Betriebszeit. Dann ist die Formulierung „35 % des Jahres“ falsch."],
  [ANZ, SB + ", Schaubild 2", "Hersteller-Datenblatt Bloom Energy (Dauerbetrieb)"],
  ["Was genau bedeuten die 35 %: Betriebsstunden, Volllaststunden oder Anteil am Strombedarf?"], typ="Zahl")

p("Kraftwerk Schlüchtern", "Wasser",
  "„Nach heutigem Stand höchstens 3.000 m³ Wasser pro Jahr.“",
  "braucht Einordnung",
  "Planwert ohne Herleitung, der sich seit September mehrfach geändert hat. Die eigene Spitzenkühlung braucht laut Schaubild bis 430 m³ pro Tag.",
  ["19.09.2026: einmalig ca. 35 m³, danach „kein weiteres Wasser“, sogar 15 m³/h Überschuss.",
   "27.09.2026, Schaubild 8: Spitzenkühlung bis ca. 430 m³/Tag; Brennstoffzellen „erzeugen“ ca. 2.300 m³/Tag.",
   "30.12.2026: höchstens 3.000 m³ im Jahr. Das wären rechnerisch 7 Spitzentage, wenn die Brennstoffzellen kein Wasser beisteuern.",
   "Die Zahl ist nicht vertraglich gesichert (anders als die 10.000 m³ in Birstein)."],
  [ANZ, SB + ", Schaubild 8"],
  ["Wie setzen sich die 3.000 m³ zusammen? Wird die Obergrenze vertraglich zugesagt?"], typ="Zahl")

p("Kraftwerk Schlüchtern", "Wasser",
  "„Luftkühlung und geschlossener Kreislauf. Keine Kühltürme.“",
  "korrekt",
  "Deckt sich mit den Unterlagen des Projektierers (Trockenkühlung). Einschränkung: An heißen Tagen ist eine Feuchtezuschaltung vorgesehen.",
  ["Schaubild 8: Trockenkühlung im Normalbetrieb, an Spitzentagen „optionale Feuchtezuschaltung (adiabatische Unterstützung)“.",
   "Selbstkritik der BI: Das Positionspapier vom 11.11.2026 (S. 6) spricht von Kühltürmen. Das deckt sich nicht mit den Plänen und sollte korrigiert werden."],
  [SB + ", Schaubild 8", PP + ", S. 6"])

p("Kraftwerk Schlüchtern", "Geld & Gewerbesteuer",
  "„Kaufpreis rund 6 Mio. € über Bodenrichtwert, rund das Fünffache.“",
  "unbelegt",
  "In keinem veröffentlichten Protokoll beziffert. Verkäuferin ist die Hessische Landgesellschaft (HLG), nicht die Stadt. Der Verkauf ist nicht beschlossen.",
  ["Amtsblatt 50/2026: Der Kaufvertrag wurde am 03.12.2026 nichtöffentlich beraten; die Beschlussvorlage wurde am 14.12.2026 zurückgezogen, neue Beratung am 25.01.2027.",
   "Verkäuferin ist die HLG im Rahmen einer Bodenbevorratungsvereinbarung. Wie viel davon nach Abzug der Kosten bei der Stadt ankommt, ist nicht öffentlich.",
   "Eigene Rechnung (unsicher): „6 Mio. über Bodenrichtwert“ und „das Fünffache“ ergeben einen Bodenwert von rund 1,5 Mio. € und einen Kaufpreis von rund 7,5 Mio. €, auf 26.553 m² etwa 280 €/m². Auf welche Fläche sich die Angabe bezieht, sagt die Seite nicht.",
   "Kaufpreis und Grunderwerbsteuer werden ggf. erst fällig, wenn alle Vorbehalte erfüllt sind (BImSchG-Genehmigung, Bebauungsplan bis 30.06.2028)."],
  [AB50, "Bodenrichtwerte: BORIS Hessen (noch abzugleichen)"],
  ["Wie hoch ist der Bodenrichtwert für das Gewerbegebiet Landwehr/Reitstück?", "Wann wird der Kaufpreis fällig, und was erhält die Stadt nach Abrechnung mit der HLG?"], typ="Zahl")

p("Kraftwerk Schlüchtern", "Geld & Gewerbesteuer",
  "„Wir garantieren der Stadt Schlüchtern für 15 Jahre Nettoeinnahmen aus dem Kraftwerk von mindestens 1 Mio. € pro Jahr. Fallen sie geringer aus, gleichen wir die Differenz über einen Zusatzkaufpreis für das Grundstück aus.“",
  "unbelegt",
  "Steht nicht im veröffentlichten Beschlusstext vom 03.12.2026. Eine Garantie der Frank Cube UG (Stammkapital einer UG) hätte zudem nur begrenzten Wert ohne Sicherheit.",
  ["Der geänderte Beschlusstext (Amtsblatt 50/2026) nennt Machbarkeitsstudie bis 30.06.2027, Bebauungsplan bis 30.06.2028, BImSchG-Antrag bis 01.10.2028, Umsiedlung der Container, Planungskostenvertrag. Eine Einnahmegarantie kommt nicht vor.",
   "Ob sie im nichtöffentlichen Vertragsentwurf steht, ist offen.",
   "Wer garantiert? Die Frank Cube UG (haftungsbeschränkt) oder eine Muttergesellschaft? Ohne Bürgschaft oder Sicherheit ist eine Garantie einer kleinen Projektgesellschaft wenig wert.",
   "1 Mio. € netto liegt unter den bisher genannten Zahlen (3,5 Mio. brutto, 1,6 Mio. nach Umlagen). Die Garantie zeigt, welches Minimum der Projektierer selbst für sicher hält."],
  [AB50, SB + ", Schaubild 3", "quellen/vorsprung_2026_09_10_bbb_neuroth_zerlegt_plaene.md (GmbHs mit je ≤ 25.000 € Stammkapital)"],
  ["Steht die Garantie im Vertragsentwurf? Wer haftet, mit welcher Sicherheit?"], typ="Zusage")

p("Kraftwerk Schlüchtern", "Arbeitsplätze",
  "„50 bis 60 Arbeitsplätze.“",
  "unbelegt",
  "Planwert ohne Betreiber. Früher hieß es „circa 60“ im Drei-Schicht-Betrieb, was zu einem Kraftwerk passt, das dauerhaft läuft, nicht zu „35 % des Jahres“.",
  ["Anzeige 19.09.2026: circa 60 Arbeitsplätze, Drei-Schicht-Betrieb mit je 20 Kräften. Rede BM 07.09.2026: „etwa 60“.",
   "Einen Betreiber, der diese Stellen schafft, gibt es nicht.",
   "Ob die Stellen am Ort entstehen oder ferngesteuert gearbeitet wird, ist offen."],
  [ANZ, REDE], ["Wer ist Arbeitgeber? Wie viele Stellen bei ferngesteuertem Betrieb?"], typ="Zahl")

p("Kraftwerk Schlüchtern", "Standort & Stadtbild",
  "„Ursprünglich war das Kraftwerk in Birstein vorgesehen. Aus Umweltgründen wird Schlüchtern bevorzugt, weil der Standort näher an den bestehenden Gasleitungen liegt.“",
  "braucht Einordnung",
  "Die Nähe zur Gasleitung ist plausibel. Sie ist aber vor allem ein Kostengrund. Laut GNZ 16.12.2026 ist Schlüchtern auch nicht der einzige mögliche Standort.",
  ["Gasleitung als Standortvorteil: nach Einschätzung der BI nachvollziehbar.",
   "„Umweltgründe“: Die Umweltfolgen (Abgase, Lärm, Wärme) fallen dann in Schlüchtern an statt in Birstein. Für Schlüchtern ist das kein Umweltvorteil.",
   "GNZ 16.12.2026, Roitman wörtlich: „Wenn es dort nicht klappt, kommt das Kraftwerk an einen anderen Ort.“"],
  [GNZ1216])

p("Kraftwerk Schlüchtern", "Technik",
  "„Brennstoffzellen erzeugen Strom elektrochemisch, ohne Verbrennung.“",
  "braucht Einordnung",
  "Technisch richtig. Aber auch ohne Flamme entsteht aus Erdgas CO₂, bei Bloom-Zellen etwa 0,3 bis 0,4 t je MWh Strom.",
  ["Hochtemperatur-Brennstoffzellen reformieren Erdgas intern zu Wasserstoff und CO. Das Abgas enthält CO₂ in ähnlicher Größenordnung wie ein modernes Gaskraftwerk.",
   "„Ohne Verbrennung“ bedeutet vor allem: weniger Stickoxide. Es bedeutet nicht: klimaneutral."],
  ["Bloom Energy, Datenblatt (CO₂ je MWh)", "BI-Nachrechnung CO₂, Projektnotiz 12.11.2026"])

p("Kraftwerk Schlüchtern", "Wasserstoff",
  "„Sobald Wasserstoff wirtschaftlich verfügbar ist, kommt er aus dem neuen Wasserstoff-Kernnetz. Blauer Wasserstoff wird nicht vor Ort hergestellt. Sein CO₂ wird bei der Herstellung abgeschieden und unterirdisch gespeichert.“",
  "braucht Einordnung",
  "Ob und wann Schlüchtern ans Wasserstoff-Kernnetz kommt, ist nicht belegt. Blauer Wasserstoff ist nicht CO₂-frei: Abscheidung erfasst nicht alles, dazu kommen Methanverluste bei der Förderung.",
  ["Früher hieß es: Umstellung „nach vier Jahren“ bzw. „ab Mitte der 2030er“ (Anzeige 19.09.2026). Jetzt: „sobald wirtschaftlich verfügbar“, also ohne Termin.",
   "Kernnetz-Anbindung Schlüchtern: in den genehmigten Kernnetz-Karten zu prüfen (Bundesnetzagentur).",
   "CO₂-Speicherung: in Deutschland bisher kaum genehmigt; die BI hält sie im Positionspapier für unrealistisch.",
   "Bis zur Umstellung läuft das Kraftwerk mit Erdgas, also unter Umständen die gesamten 15 Jahre."],
  [ANZ, GNZ1216, PP + ", S. 3–4", "Bundesnetzagentur, Wasserstoff-Kernnetz: https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Wasserstoff/Kernnetz/start.html"],
  ["Gibt es eine konkrete Kernnetz-Leitung bis Schlüchtern, mit Jahr?"])

p("Kraftwerk Schlüchtern", "Luft & Gesundheit",
  "„Aus dem Kraftwerk kommen vor allem CO₂ und Wasserdampf sowie geringe Mengen Stickoxide. Sie bleiben auf einem Niveau, das den Menschen in Schlüchtern nicht schadet.“",
  "unbelegt",
  "Vorwegnahme eines Gutachtens, das es nicht gibt. Die Seite sagt selbst: Die genauen Emissionswerte liegen erst vor, wenn die Anlage im Detail geplant ist.",
  ["Gasmotoren stoßen neben NOx auch Kohlenmonoxid, Formaldehyd und unverbranntes Methan aus.",
   "Schaubild 7 (27.09.2026): „Heute gezeigte Werte sind Planungswerte; verbindlich werden sie mit Herstellerdaten, Gutachten und Genehmigungsunterlagen.“",
   "Die Tallage (Kinzigtal, Inversionswetterlagen) muss die Ausbreitungsrechnung zeigen."],
  [SB + ", Schaubild 7", FC + ", Kraftwerk_Schluechtern („Die genauen Emissionswerte liegen vor, sobald …“)"])

p("Kraftwerk Schlüchtern", "Sicherheit",
  "„Vor Ort sind keine Brennstofflager und keine Brennstofftanks geplant. Erdgas und Wasserstoff kommen ausschließlich per Leitung. Für die Abgasreinigung ist ein Tank mit Harnstofflösung (AdBlue) vorgesehen.“",
  "braucht Einordnung",
  "Deckt sich mit der Anzeige vom 19.09.2026 (keine Gas- oder Wasserstofftanks). Das Schaubild vom 27.09.2026 zeigt allerdings mehrere Tanks. Verbindlich wird es erst im Genehmigungsantrag.",
  ["Anzeige 19.09.2026: „weder Gas- noch Wasserstofftanks vorgesehen“.",
   "Schaubild 4: Gebäude mit einem Schornstein und mehreren Tanks (Zweck nicht beschriftet).",
   "Im Positionspapier spricht die BI von „großen Mengen hochgiftigen Ammoniaks“. Wenn Harnstofflösung geplant ist, sollte die BI das anpassen."],
  [ANZ, SB + ", Schaubild 4", PP + ", S. 5"])

p("Kraftwerk Schlüchtern", "Verfahren & Transparenz",
  "„Die nächsten zehn Monate: Reservierung der Gasversorgung, Machbarkeitsstudie, Änderung des Bebauungsplans laufen parallel. Danach Genehmigungsverfahren nach BImSchG.“",
  "braucht Einordnung",
  "Weicht vom städtischen Beschlussentwurf ab: Machbarkeitsstudie bis 30.06.2027, Bebauungsplan bis 30.06.2028, BImSchG-Antrag bis 01.10.2028. Die Zeitpläne wurden schon mehrfach verschoben.",
  ["Amtsblatt 50/2026: Fristen 30.06.2027 / 30.06.2028 / 01.10.2028.",
   "Schaubild 6 (27.09.2026): Machbarkeitsstudie Q4 2026, Genehmigung Q3/Q4 2027.",
   "Osthessen-News 27.08.2026 (BM): Gutachten bis zur Kaufentscheidung im 4. Quartal 2026. Rede 07.09.2026: Planungsabschluss Ende 2027."],
  [AB50, SB + ", Schaubild 6", REDE], typ="Zeitplan")

p("Kraftwerk Schlüchtern", "Luft & Gesundheit",
  "„Zusage: Die Vorgaben für den Luftkurort werden eingehalten. Gemessen werden dafür Stickstoffdioxid, Feinstaub, Ruß und Grobstaub. Prädikate wie „Luftkurort“ überprüft das Regierungspräsidium Kassel regelmäßig, spätestens alle zehn Jahre.“",
  "braucht Einordnung",
  "Verfahren richtig beschrieben: In Hessen erkennt das Land über das RP Kassel an, befristet auf in der Regel zehn Jahre. Die Zusage selbst ist ohne Gutachten nicht prüfbar, und der Luftkurort hängt auch an Landschaft und Erholungswert, nicht nur an Messwerten.",
  ["Kurort-Verordnung Hessen § 3: Antrag beim RP Kassel, Befristung in der Regel zehn Jahre, Prüfung vor Ablauf.",
   "Die Messgrößen stammen aus den Begriffsbestimmungen des Heilbäderverbands (Luftqualität). Dazu kommen Anforderungen an Klima, Landschaft und Erholung.",
   "Ein Großkraftwerk mit 60-m-Schornsteinen kann das Erscheinungsbild als Erholungsort beeinträchtigen, auch wenn alle Messwerte eingehalten werden (Einschätzung der BI)."],
  [KURORT, "Begriffsbestimmungen Heilbäderverband, Stand 11/2017 (RP Kassel)"], typ="Zusage")

p("Kraftwerk Schlüchtern", "Verfahren & Transparenz",
  "„Gleich zu Beginn gab es in Schlüchtern zwei Informationsveranstaltungen mit offenen Fragerunden.“",
  "irreführend",
  "Die zwei Abende (08./09.09.2026, Café Fabrice, je höchstens 60 Plätze) fanden erst nach dem Prüfauftrag der Stadtverordneten am 07.09.2026 statt. Verhandelt wurde seit etwa April/Mai 2026 ohne Öffentlichkeit.",
  ["Verhandlungen BM/Projektierer ab ca. April/Mai 2026; Fraktionen erhielten die Vorlage am 13.08.2026; öffentlich ab 25./26.08.2026.",
   "Stavo 07.09.2026: Prüfauftrag (19:7:4). Die „Bürgerdialoge“ folgten am 08./09.09.2026.",
   "„Gleich zu Beginn“ stimmt also nur für den öffentlichen Teil, nicht für das Vorhaben."],
  [AB40, REDE, "quellen/zeitlicher_ablauf_verhandlungen.md"])

p("Kraftwerk Schlüchtern", "Verfahren & Transparenz",
  "„Wir legen der Stadt alle Gutachten und Planungen einschließlich der Machbarkeitsstudie vor dem Satzungsbeschluss offen.“",
  "braucht Einordnung",
  "Eine Zusage, deren Einhaltung offen ist. „Der Stadt offenlegen“ ist nicht dasselbe wie „öffentlich machen“. Bisherige Zusagen zu Terminen (Betreiber bis Mitte Oktober, Gutachten bis Q4 2026) wurden nicht eingehalten.",
  ["Betreiber sollte bis Mitte Oktober 2026 genannt werden (Anzeige 19.09.2026). Stand 30.12.2026: nicht genannt.",
   "Die Planrechnung „liegt der Stadt vor“, ist aber nicht öffentlich.",
   "Die Stavo hat am 07.09.2026 eine 14-Tage-Klausel für alle Prüfungs- und Verhandlungsergebnisse beschlossen. Ergebnisse sind bisher nicht öffentlich."],
  [ANZ, AB40], ["Werden die Gutachten auch der Öffentlichkeit zugänglich gemacht, und wann?"], typ="Zusage")

p("Kraftwerk Schlüchtern", "Verfahren & Transparenz",
  "„Die Sicherung des Grundstücks ist nur der erste Schritt.“",
  "irreführend",
  "Das Grundstück ist nicht gesichert. Die Beschlussvorlage zum Verkauf wurde am 14.12.2026 zurückgezogen; die Stavo soll erst am 25.01.2027 entscheiden.",
  ["Amtsblatt 50/2026, S. 13: BM Möller zog die Vorlage zurück; Bürgerinformation 18.01.2027 im KuBe, Beschluss am 25.01.2027 geplant.",
   "Selbst der Beschlussentwurf sieht nur ein „exklusives, nicht dinglich gesichertes Recht“ vor, unter der Bedingung einer Machbarkeitsstudie bis 30.06.2027."],
  [AB50])

p("Kraftwerk Schlüchtern", "Geld & Gewerbesteuer",
  "„Ansiedlungsgarantie: Vorgesehen ist, dass die Betreibergesellschaft ihren steuerlichen Sitz in Schlüchtern nimmt.“",
  "braucht Einordnung",
  "„Vorgesehen“ ist keine Garantie, und den Betreiber gibt es nicht. Gewerbesteuer fällt ohnehin an der Betriebsstätte an; wichtiger ist, ob der Gewinn in Schlüchtern anfällt oder über Leasing und Konzernstrukturen woanders.",
  ["Der Begriff „Garantie“ steht neben „vorgesehen“: Das ist eine Absicht.",
   "Laut Anzeige 19.09.2026 soll die Gewerbesteuer vor allem über Leasingraten entstehen. Wer die Leasinggesellschaft ist und wo sie sitzt, ist offen.",
   "Hat ein Betreiber mehrere Betriebsstätten, wird die Gewerbesteuer zerlegt."],
  [ANZ], ["Wer ist Leasinggeber, wer Betreiber, wo werden die Gewinne versteuert?"], typ="Zusage")

p("Kraftwerk Schlüchtern", "Geld & Gewerbesteuer",
  "„Gewerbesteuer: nach derzeitiger Planung im Durchschnitt rund 3,5 Mio. € pro Jahr.“",
  "braucht Einordnung",
  "Der Projektierer selbst rechnet: 3,76 Mio. brutto, rund 3,4 Mio. nach Umlage, rund 1,6 Mio. pro Jahr für den Gemeindehaushalt nach Kreis- und Schulumlage. Ohne Betreiber und Vertrag ist das eine indikative Rechnung.",
  ["Schaubild 3: Gewerbeertrag Ø 28,2 Mio. €, Messbetrag 0,99 Mio., brutto 3,76 Mio., netto rd. 3,4 Mio., Gemeindehaushalt rd. 1,6 Mio. €/Jahr; Hinweis „indikative, vereinfachte Berechnung“.",
   "Die von der Stavo am 07.09.2026 (Punkt 10) beauftragte „belastbare wirtschaftliche und steuerliche Bewertung“ ist nicht veröffentlicht.",
   "Was bei der Stadt bleibt, sind laut dieser Rechnung nicht 3,5, sondern rund 1,6 Mio. € im Jahr."],
  [SB + ", Schaubild 3", AB40, PP + ", S. 6"], typ="Zahl")

p("Kraftwerk Schlüchtern", "Strom & Netz",
  "„Strom für das Industriegebiet: Das Kraftwerk kann Strom für Betriebe vor Ort bereitstellen.“",
  "braucht Einordnung",
  "Möglich, aber offen zu welchen Bedingungen. Wenn das Kraftwerk nur etwa 35 % des Jahres läuft, kann es keine dauerhafte Versorgung zusagen. Zudem: „Industriegebiet“ ist bisher ein Gewerbegebiet.",
  ["Schaubild 1: „10 MW für Gewerbe“ als „zusätzliche Stromoption“.",
   "Der Standort ist ein Gewerbegebiet; das Vorhaben braucht eine Bebauungsplanänderung (Sondergebiet). Die Seite nennt es bereits „Industriegebiet“."],
  [SB + ", Schaubild 1"])

p("Kraftwerk Schlüchtern", "Strom & Netz",
  "„Niedrigere Netzkosten: Nach unserer Planung entfallen Redispatch-Kosten für 105 MW über rund 5.000 Stunden im Jahr.“",
  "widersprüchlich",
  "Passt rechnerisch nicht zu den eigenen 5 % abgeregeltem Windstrom: 105 MW × 5.000 h = 525 GWh, das wären rund ein Drittel des Jahresbedarfs des Rechenzentrums.",
  ["Rechenzentrum: 160 MW IT-Leistung, 200 MVA. Jahresbedarf grob 1,4 bis 1,75 TWh.",
   "5 % davon (der genannte Anteil „Windstrom, der sonst abgeregelt würde“) sind 70 bis 90 GWh, nicht 525 GWh.",
   "Ob und in welchem Umfang Redispatch-Kosten tatsächlich entfallen, entscheidet der Netzbetreiber. Ein Beleg fehlt.",
   "Achtung: Rechnung der KI, Annahmen zum Jahresbedarf bitte prüfen."],
  [FC + ", Rechenzentrum_Birstein (Leistung)"], ["Woher stammen 105 MW und 5.000 Stunden?"], typ="Zahl")

p("Kraftwerk Schlüchtern", "Wärme",
  "„Wärme und Kühlung: Die Wärme aus dem Kraftwerk kann für Fernwärme und Kühlung in Schlüchtern genutzt werden. Die Planung dafür liegt beim örtlichen Versorger.“",
  "braucht Einordnung",
  "Die Verantwortung wird an den Versorger weitergereicht. Ein Netz gibt es nicht, und eine Wärmequelle für nur 15 Jahre trägt den Aufbau eines Netzes kaum. Die Angaben zur Wärmemenge widersprechen sich.",
  ["Wärmeangaben: 200 MW (Schaubild 4), 26 MWth Fernwärme-Potential RhönEnergie (Schaubild 2), „etwa 50 MW für bis zu 10.000 Haushalte“ (BM Möller), 100 MW im Winter (Rede 07.09.2026).",
   "Rede BM: „heute gibt es hier noch kein Fernwärmenetz“.",
   "Fernwärmenetze brauchen erfahrungsgemäß 5 bis 10 Jahre von Planung bis Betrieb. Bei 15 Jahren Kraftwerkslaufzeit bliebe wenig Nutzungszeit (Einschätzung der BI)."],
  [SB + ", Schaubilder 2 und 4", REDE, "quellen/zitat_moeller_fernwaerme.md", "quellen/fernwaerme_vs_glasfaser_bauaufwand.md"])

p("Kraftwerk Schlüchtern", "Bau & Maße",
  "Bildunterschrift: „rund 20 Meter hohes Gebäude, rund 60 Meter hohe Schornsteine“ (Bild „Fiktion / Wirklichkeit“).",
  "braucht Einordnung",
  "Die Maße decken sich mit früheren Angaben (Gebäude 160 × 90 × 20 m, Schornsteine bis 60 m). Das Bild selbst zeigt Windräder im Hintergrund, die vom Standort aus nicht zu sehen sind, und eine wechselnde Zahl von Schornsteinen.",
  ["GNZ 26.08.2026: 160 m lang, 90 m breit, 20 m hoch, Schornsteine bis 60 m.",
   "BM Möller 07.09.2026: Schornsteine „maximal 50 % höher als bisherige Funktürme“.",
   "Prüfung der BI vom 30.12.2026: Das nächste Windrad (E-115, Breitenbach, 207 m) steht rund 3,7 km entfernt; das Bild nennt 270 m. Schornsteinzahl: Rendering 3, Schaubild 4 einer, dieses Bild 2.",
   "Die Grundfläche von 14.400 m² entspricht 54 % der vier Flurstücke (26.553 m²)."],
  [GNZ0826, REDE, "Prüfung „Fiktion vs. Wirklichkeit“ der BI, 30.12.2026 (socialmedia-posts/pruefung_fiktion_wirklichkeit/)"])

# ---------------------------------------------------------------- Faktencheck: Fiktion/Fakt-Paare Schlüchtern
FK = "Faktencheck"
p(FK, "Wasser", "„Es ist keine Verdunstungskühlung geplant.“",
  "widersprüchlich",
  "Das eigene Schaubild 8 vom 27.09.2026 sieht an Spitzentagen eine „adiabatische Unterstützung“ vor, also Verdunstungskühlung, mit bis zu 430 m³ Wasser pro Tag.",
  ["Schaubild 8: „Optionale Feuchtezuschaltung (adiabatische Unterstützung)“, „Leichte, lokale Erhöhung der Luftfeuchte“.",
   "Richtig ist: Keine dauerhafte Nasskühlung und keine Kühltürme."],
  [SB + ", Schaubild 8"], fiktion="„Das Kraftwerk verbraucht viel Wasser und kühlt mit Verdunstung.“", typ="Fiktion/Fakt")

p(FK, "Wasser", "„Für die gesamte Anlage gehen wir derzeit von höchstens 3.000 m³ pro Jahr aus. Das entspricht etwa dem Jahresverbrauch von 65 Einwohnern.“",
  "braucht Einordnung",
  "Die Umrechnung stimmt (3.000 m³ ÷ 65 ≈ 46 m³ pro Kopf und Jahr, rund 126 l am Tag). Die Ausgangszahl ist ein Planwert ohne Herleitung (siehe Punkt „höchstens 3.000 m³“).",
  ["Rechnung geprüft: 125 l × 365 = 45,6 m³ pro Person; 3.000 ÷ 45,6 = 66 Personen."],
  [SB + ", Schaubild 8"], typ="Zahl")

p(FK, "Wasser", "„An heißen Sommertagen läuft das Kraftwerk nach heutiger Planung meist nicht, weil dann genug erneuerbarer Strom verfügbar ist.“",
  "unbelegt",
  "Kein Beleg. Gerade an heißen Tagen braucht ein Rechenzentrum viel Kühlstrom, und nachts liefert Solar nichts. Die eigene Wasserbilanz rechnet ausdrücklich mit Spitzentagen.",
  ["Schaubild 8 kalkuliert die Wasserbilanz „an Spitzentagen“, also für heiße Tage im Betrieb.",
   "Laut Anzeige 19.09.2026 werden die Brennstoffzellen-Wasserreserven ab etwa 36 °C zur Kühlung der Gasmotoren genutzt. Das setzt Betrieb an heißen Tagen voraus."],
  [SB + ", Schaubild 8", ANZ])

p(FK, "Wasser", "„Es sind keine Kühltürme geplant.“",
  "korrekt",
  "Stimmt mit den Plänen überein (Trockenkühlung). Die im Positionspapier der BI genannten Kühltürme und der „Industrieschnee“ beruhen auf einer Annahme, die durch die Unterlagen nicht gedeckt ist.",
  ["Schaubild 8: Trockenkühlung, kein Kühlturm.",
   "Empfehlung: Den Punkt Kühltürme/Industrieschnee im Positionspapier korrigieren."],
  [SB + ", Schaubild 8", PP + ", S. 6"], fiktion="„Kühltürme erzeugen im Winter Industrieschnee.“", typ="Fiktion/Fakt")

p(FK, "Luft & Gesundheit", "„Erdgas verbrennt praktisch ohne Feinstaub und ohne Ruß.“",
  "braucht Einordnung",
  "Im Vergleich zu Kohle oder Diesel richtig. Gasmotoren stoßen aber Stickoxide, Kohlenmonoxid, Formaldehyd und unverbranntes Methan aus; NOx trägt über Sekundärbildung zum Feinstaub bei.",
  ["44. BImSchV regelt für Gasmotoren eigene Grenzwerte für NOx, CO und Formaldehyd. Das zeigt, dass diese Stoffe relevant sind.",
   "Die Ausbreitung im Tal (Inversionslagen) soll laut Seite erst berechnet werden."],
  ["44. BImSchV", FC], fiktion="„Das Kraftwerk bläst Feinstaub und Ruß ins Tal.“", typ="Fiktion/Fakt")

p(FK, "Luft & Gesundheit", "„Wir halten die Luftkurort-Werte ein. CO₂ gehört nicht dazu.“",
  "braucht Einordnung",
  "Dass CO₂ kein Luftkurort-Messwert ist, stimmt. Die Zusage ist ohne Luftgutachten nicht prüfbar. Und die Kritik der BI bezieht sich auch auf Stadtbild, Erholung und Image, nicht nur auf Messwerte.",
  ["Siehe Punkt zur Luftkurort-Zusage (Kraftwerk Schlüchtern).",
   "Die BI vermischt CO₂ und Luftqualität nach eigenem Positionspapier nicht: CO₂ wird dort als Klimathema behandelt, Luftqualität separat (Stickoxide, Feinstaub, Tallage)."],
  [KURORT, PP + ", S. 4"], fiktion="„Mit dem Kraftwerk ist Schlüchtern kein Luftkurort mehr.“", typ="Fiktion/Fakt")

p(FK, "Standort & Stadtbild", "„Der Standort liegt in einem bestehenden Gewerbegebiet.“",
  "braucht Einordnung",
  "Stimmt heute. Für das Kraftwerk soll der Bebauungsplan aber zu einem Sondergebiet geändert werden. Aus dem Gewerbegebiet würde ein Industriestandort.",
  ["Amtsblatt 50/2026: Änderung des Flächennutzungsplans in den Bauausschuss verwiesen; Bebauungsplan bis 30.06.2028 als Bedingung.",
   "Schaubild 5 des Projektierers nennt das Umfeld selbst „industriell geprägt“."],
  [AB50, SB + ", Schaubild 5"])

p(FK, "Lärm", "„Das Kraftwerk läuft nicht dauernd. Und für Lärm gelten feste Grenzen.“",
  "braucht Einordnung",
  "Grenzwerte nach TA Lärm gelten, richtig. „Läuft nicht dauernd“ widerspricht den früheren Angaben zum Dauerbetrieb der Brennstoffzellen. Dachlüfter der Trockenkühlung laufen, solange Wärme abgeführt wird.",
  ["Siehe Punkt „läuft nur etwa 35 % des Jahres“.",
   "Anzeige 19.09.2026: Lärm aus ca. 100 m Entfernung nicht mehr herauszuhören (Schätzung der Planer, ohne Gutachten).",
   "Die nächsten Wohnstraßen liegen rund 650 m entfernt, Elm rund 1 km (Messung der BI im Luftbild)."],
  [ANZ, "Messung der BI, DOP20 Hessen"], fiktion="„Die Anwohner müssen mit Dauerlärm leben.“", typ="Fiktion/Fakt")

p(FK, "Sicherheit", "„Ein Kraftwerk ist kein Chemiebetrieb.“",
  "braucht Einordnung",
  "Begrifflich richtig. Die BI hatte von „Merkmalen eines großchemischen Betriebs“ gesprochen, wegen angenommener Ammoniak-Lagerung. Wenn nur Harnstofflösung geplant ist, entfällt dieses Argument weitgehend.",
  ["Positionspapier S. 5: „große Mengen hochgiftigen Ammoniaks“, „Merkmale eines großchemischen Betriebs“.",
   "Der Projektierer plant laut Seite Harnstofflösung (AdBlue), kein Ammoniak. Verbindlich wird das im Genehmigungsantrag."],
  [PP + ", S. 5"], fiktion="„In Schlüchtern entsteht ein großchemischer Betrieb.“", typ="Fiktion/Fakt")

p(FK, "Sicherheit", "„Von einem Tank mit Harnstofflösung geht für Anwohner praktisch keine Gefahr aus.“",
  "korrekt",
  "Harnstofflösung 32,5 % (AdBlue) ist nach CLP-Verordnung nicht als gefährlich eingestuft, nicht brennbar. Zutreffend, sofern es bei Harnstoff statt Ammoniak bleibt.",
  ["Sicherheitsdatenblätter AdBlue: keine Einstufung nach CLP.",
   "Offen: Menge und Lage des Tanks; Ammoniak entsteht bei Zersetzung (Hitze, Brand)."],
  ["Sicherheitsdatenblatt AdBlue (z. B. Hersteller-SDB)"],
  fiktion="„Für die Abgasreinigung steht ein Chemikalientank am Kraftwerk. Das gefährdet die Anwohner.“", typ="Fiktion/Fakt")

p(FK, "Sicherheit", "„Gaskraftwerke sind eine bewährte Technik, die es seit Jahren gibt und die in Deutschland sicher betrieben wird.“",
  "braucht Einordnung",
  "Für klassische Gaskraftwerke weitgehend zutreffend. Geplant ist aber eine in Deutschland unübliche Kombination: Brennstoffzellen im Maßstab von rund 130 bis 200 MW, später Wasserstoff. Für diese Größe fehlt die Betriebserfahrung hierzulande.",
  ["Die Seite widerlegt eine Behauptung („Super-GAU“), deren Urheber sie nicht nennt. Die BI spricht im Positionspapier von einem Restrisiko, nicht von einem Super-GAU.",
   "Der Leipzig-Unfall 1994 ist von der KI noch nicht überprüft.",
   "Wasserstoff hat ein anderes Risikoprofil als Erdgas (Zündenergie, Explosionsbereich). Das gilt ab der Umstellung."],
  [PP + ", S. 5"], ["Quelle für den Unfall in Leipzig 1994?"],
  fiktion="„Ein Gaskraftwerk kann einen Super-GAU verursachen.“", typ="Fiktion/Fakt")

p(FK, "Klima & Energie", "„Nach unserer Planung verursacht das Konzept weniger CO₂ als Strom aus dem Netz.“",
  "braucht Einordnung",
  "Für das Gesamtsystem Rechenzentrum mag das rechnerisch stimmen, weil 60 % Wind eingerechnet werden. Das Kraftwerk selbst stößt laut Projektierer rund 180.000 bis 188.000 t CO₂ pro Jahr in Schlüchtern aus.",
  ["Schaubild 9: 720.000 t in 4 Jahren Erdgasbetrieb (≈ 180.000 t/Jahr); ab 2034 setzt das Plakat Wasserstoff mit 0 t an.",
   "Anzeige 19.09.2026: Planer gehen von ca. 188.000 t CO₂ pro Jahr aus.",
   "Gasstrom liegt je kWh in ähnlicher Größe wie der heutige Netzmix (Brennstoffzelle rund 0,31–0,38 t/MWh, Gasmotor rund 0,46 t/MWh; Netz 2024 laut UBA rund 0,36 t/MWh). Der Vorteil entsteht durch den eingerechneten Wind, nicht durch das Kraftwerk.",
   "Wenn die Umstellung auf Wasserstoff ausbleibt, gilt der Erdgaswert für die gesamte Laufzeit."],
  [SB + ", Schaubild 9", ANZ, "UBA, CO₂-Emissionsfaktor Strommix (noch abzugleichen)"],
  fiktion="„Strom aus dem Netz wäre besser fürs Klima als dieses Kraftwerk.“", typ="Fiktion/Fakt")

p(FK, "Klima & Energie", "„Nach heutigem Stand ist es die sauberste Lösung, die machbar ist.“",
  "irreführend",
  "Werturteil. Alternativen wie großer Batteriespeicher plus Netz, Standort mit Netzanschluss oder kleineres Rechenzentrum werden nicht ernsthaft verglichen.",
  ["Heise/dpa 21.12.2026: Batteriespeicher Pulverdingen 1 GW / 4 GWh, genehmigt in unter 24 Monaten (Einordnung der BI: 4 GWh ≈ 20 h Bedarf des Rechenzentrums).",
   "„Machbar“ meint hier: machbar für dieses Rechenzentrum an diesem Standort zu diesen Kosten."],
  ["quellen/heise_2026_12_21_xxl_batteriespeicher_pulverdingen.md"],
  fiktion="„Für die Umwelt gäbe es bessere Lösungen als dieses Kraftwerk.“", typ="Fiktion/Fakt")

p(FK, "Betrieb & Laufzeit", "„Das Kraftwerk läuft nur etwa 35 % des Jahres.“",
  "widersprüchlich",
  "Siehe Hauptpunkt zur Laufzeit: Widerspricht den eigenen Wärmezahlen (≈ 66 % des Jahres) und den Angaben vom 19.09.2026 (Brennstoffzellen 80 %, nur Gasmotoren 23 Tage).",
  ["„Störenden Motorenlärm gibt es auch im Betrieb nicht“ ist eine Behauptung ohne Schallgutachten."],
  [SB + ", Schaubild 2", ANZ],
  fiktion="„Das Kraftwerk läuft rund um die Uhr, 365 Tage im Jahr.“", typ="Fiktion/Fakt")

p(FK, "Wasserstoff", "„Blauer Wasserstoff kommt aus dem neuen Wasserstoff-Kernnetz. Vor Ort wird er nicht hergestellt.“",
  "braucht Einordnung",
  "Die BI hatte im Positionspapier angenommen, dass mangels Pipeline vor Ort reformiert werden müsste. Die jetzige Aussage widerspricht dem, setzt aber eine Kernnetz-Anbindung voraus, die nicht belegt ist. Für die Erdgas-Phase gilt: Die Brennstoffzellen reformieren intern, dabei entsteht CO₂.",
  ["Positionspapier S. 4: Reformation vor Ort angenommen.",
   "„Wie ein Durchlauferhitzer“: Das CO₂ aus dem Erdgas entsteht trotzdem in Schlüchtern."],
  [PP + ", S. 4"], fiktion="„In Schlüchtern wird blauer Wasserstoff hergestellt.“", typ="Fiktion/Fakt")

p(FK, "Klima & Energie", "„Brennstoffzellen gehören zu den effizientesten Arten, aus Gas Strom zu erzeugen. Sie geben weniger Abwärme ab als ein herkömmliches Kraftwerk.“",
  "braucht Einordnung",
  "Gegenüber Gasmotoren richtig (Bloom-SOFC rund 53–65 % elektrisch). Moderne GuD-Kraftwerke erreichen ähnliche Werte. „Weniger Abwärme“ steht im Gegensatz zum Fernwärme-Versprechen von 50 bis 200 MW.",
  ["Wenn wenig Abwärme entsteht, gibt es auch wenig Fernwärme. Beides gleichzeitig zu versprechen, passt nicht zusammen."],
  [SB + ", Schaubilder 2 und 4"], fiktion="„Das Kraftwerk verschwendet Energie.“", typ="Fiktion/Fakt")

p(FK, "Klima & Energie", "„Ein Netzanschluss in dieser Größe steht erst in rund 15 Jahren zur Verfügung.“",
  "unbelegt",
  "Siehe Punkt „fester Netzanschluss in rund 15 Jahren“. Kein Beleg des Netzbetreibers.",
  [], [], fiktion="„Ein Netzanschluss oder Wind, Solar und Speicher würden heute schon reichen.“", typ="Fiktion/Fakt", standort="beide")

p(FK, "Geld & Gewerbesteuer", "„Das wirtschaftliche Risiko trägt der Investor, nicht die Stadt.“",
  "braucht Einordnung",
  "Für die Investition stimmt das. Die Stadt trägt aber Kosten für Verwaltung, externe Anwälte und Gremien, ein Planungskostenvertrag ist erst beauftragt, nicht abgeschlossen. Dazu kommen Risiken für Image, Immobilienwerte und ein mögliches Fernwärmenetz.",
  ["Amtsblatt 50/2026: Kanzlei Karpenstein Longo Nübel (RA Engel) für die Stadt tätig. Planungskostenvertrag ist Teil der zurückgezogenen Vorlage.",
   "„Rechnet sich das Kraftwerk nicht, wird es nicht gebaut“: Bis dahin sind Kosten bei der Stadt schon entstanden.",
   "Wird gebaut und rechnet sich später nicht, kann ein Leerstand oder Rückbaufall entstehen. Ob Rückbausicherheiten vorgesehen sind, ist offen."],
  [AB50], ["Wie hoch sind die bisherigen Kosten der Stadt (Kanzlei, Verwaltung)?", "Sind Rückbausicherheiten vorgesehen?"],
  fiktion="„Die Stadt trägt das Risiko, wenn sich das Kraftwerk nicht rechnet.“", typ="Fiktion/Fakt")

p(FK, "Geld & Gewerbesteuer", "„Die Planrechnung liegt der Stadt vor. Sie kann jederzeit eigene Berechnungen anstellen.“",
  "braucht Einordnung",
  "Eine Planrechnung ist nicht öffentlich. Bekannt ist nur die „indikative“ Rechnung auf Schaubild 3. Die von der Stavo beauftragte belastbare Bewertung liegt nicht vor.",
  ["Stavo 07.09.2026, Beschlusspunkt 10: belastbare wirtschaftliche und steuerliche Bewertung."],
  [AB40, SB + ", Schaubild 3"])

p(FK, "Betreiber & Projektierer", "„Gebaut und betrieben wird das Kraftwerk von einem Energieversorger.“",
  "unbelegt",
  "Es gibt keinen Betreiber. Die Ankündigung „bis Mitte Oktober 2026“ wurde nicht eingehalten. Die Seite selbst schreibt: Ein Betreiber könne erst nach Machbarkeitsstudie verbindlich anbieten.",
  ["Anzeige 19.09.2026: Betreiber „schätzungsweise bis Mitte Oktober“.",
   "Stand 30.12.2026: kein Betreiber genannt (auch für Birstein: „Gespräche laufen“).",
   "Die Formulierung im Präsens („wird gebaut und betrieben“) suggeriert eine Festlegung, die es nicht gibt."],
  [ANZ, FC + ", Faktencheck (Begründung)"],
  fiktion="„Ein Immobilienentwickler ohne Kraftwerkserfahrung soll das Kraftwerk betreiben.“", typ="Fiktion/Fakt")

p(FK, "Betreiber & Projektierer", "„Dr. David Roitman, seit 2003 in der Immobilienbranche und seit 2012 mit eigenen Unternehmen. Er war nie insolvent, keine seiner Gesellschaften war je insolvent, und alle angekündigten Projekte wurden umgesetzt.“",
  "nicht prüfbar",
  "Selbstauskunft. Insolvenzfreiheit lässt sich über das Insolvenzregister nur eingeschränkt prüfen; „alle angekündigten Projekte umgesetzt“ ist nicht nachprüfbar. Kraftwerkserfahrung wird nicht behauptet.",
  ["Die Aussage bestätigt indirekt den Kritikpunkt: Erfahrung im Kraftwerksbau oder -betrieb wird nicht genannt.",
   "Projektgesellschaften mit 25.000 € Stammkapital (laut BBB/Vorsprung 10.09.2026)."],
  ["quellen/vorsprung_2026_09_10_bbb_neuroth_zerlegt_plaene.md", "Insolvenzbekanntmachungen: www.insolvenzbekanntmachungen.de (noch zu prüfen)"],
  standort="beide")

p(FK, "Verfahren & Transparenz", "„Entschieden wird erst, wenn alle Gutachten vorliegen.“",
  "braucht Einordnung",
  "Formal richtig für den Satzungsbeschluss. Vorentscheidungen fallen aber schon jetzt: Prüfauftrag (07.09.2026), Grundstücksverkauf mit Exklusivrecht (geplant 25.01.2027), Änderung des Flächennutzungsplans.",
  ["Stavo 14.12.2026: Gaskraftwerk-Kommission 25:0:4; FNP-Änderung in den Bauausschuss 20:8:2.",
   "„Wer die Gutachten stoppen will, verhindert die Antworten“: Die BI fordert, die Prüfung zu beenden, weil sie Ausschlussgründe schon jetzt sieht. Das ist eine politische Position, keine Verhinderung von Antworten."],
  [AB50, PP + ", S. 1"], fiktion="„Die Entscheidung ist längst gefallen.“", typ="Fiktion/Fakt")

# ---------------------------------------------------------------- Birstein
BI = "Rechenzentrum Birstein"
p(BI, "Birstein", "„Höchstens 10.000 m³ im Jahr. Freiwillig zugesagt, vertraglich festgeschrieben.“",
  "nicht prüfbar",
  "Laut Seite im städtebaulichen Vertrag mit Birstein geregelt; der Vertrag liegt der BI nicht vor. Die Seite verweist auf die Birsteiner Nachrichten KW 30/2026.",
  ["Quelle zum Abgleich: Birsteiner Nachrichten KW 30/2026 (Link auf frankcube.de)."],
  ["https://www.birstein.de/eigene_dateien/rathaus-verwaltung/birsteiner_nachrichten/2018/birsteinernachrichtenkw30_2026.pdf"],
  standort="Birstein", fiktion="„Das Rechenzentrum verbraucht unser Trinkwasser.“", typ="Fiktion/Fakt")

p(BI, "Birstein", "„Der Bebauungsplan ist seit Juli 2026 rechtskräftig.“",
  "nicht prüfbar",
  "Plausibel (Birstein hat am 11.06.2026 das Bürgerbegehren abgelehnt). Bekanntmachung noch nicht von der BI geprüft.",
  ["hessenschau 12.06.2026: Gemeindevertretung Birstein lehnt Bürgerbegehren ab."],
  ["Projektnotiz Zeitachse, hessenschau 12.06.2026"], standort="Birstein",
  fiktion="„Das Baurecht steht auf der Kippe.“", typ="Fiktion/Fakt")

p(BI, "Birstein", "„Bis zu 20 Mio. € Wärme- und Klimafonds für die Gemeinde Birstein.“",
  "braucht Einordnung",
  "„Bis zu“ ist ein Höchstbetrag, gezahlt in Jahresanteilen. Bedingungen und Mindestbetrag sind nicht genannt. Für Schlüchtern ist kein vergleichbarer Fonds zugesagt, obwohl dort Kraftwerk und Abgase stehen.",
  ["GNZ 26.08.2026: Für Schlüchtern war ein Fonds „angedacht“ (BM). Auf frankcube.de fehlt er für Schlüchtern.",
   "Birstein bekommt Fonds und Rechenzentrum, Schlüchtern die Emissionen (Einschätzung der BI)."],
  [GNZ0826, GNZ1216], standort="beide", typ="Zahl")

p(BI, "Birstein", "„Rechenzentrum: 200 MVA Anschlussleistung, 160 MW IT-Leistung, Inbetriebnahme Mitte bis Ende 2029.“",
  "braucht Einordnung",
  "Andere Quellen nannten bis zu 200 MW IT-Leistung. 2029 liegt vor dem Kraftwerk (Bau ab 2028, rund zwei Jahre). Woher kommt der Strom bis dahin?",
  ["Energie & Management 28.08.2026: bis 200 MW IT auf 11 ha.",
   "Kraftwerk: Bau frühestens nach BImSchG-Genehmigung; Antrag laut Beschlussentwurf bis 01.10.2028."],
  [EM, AB50], ["Wie wird das Rechenzentrum zwischen 2029 und Fertigstellung des Kraftwerks versorgt?"], standort="Birstein", typ="Zahl")

p(BI, "Birstein", "„Das Rechenzentrum läuft mit 65 % Windstrom, höchstens 35 % Erdgas, Kohlestrom: null.“",
  "braucht Einordnung",
  "Siehe Punkt Energiemix. Die Gasobergrenze soll im Birsteiner Vertrag stehen; die Windmenge und die Herkunft sind nicht belegt.",
  [], [FC + ", Rechenzentrum_Birstein"], standort="Birstein", fiktion="„Das Rechenzentrum läuft mit Gas und Kohlestrom.“", typ="Fiktion/Fakt")

# ---------------------------------------------------------------- Chancen
CH = "Chancen"
p(CH, "Geld & Gewerbesteuer", "„Auch ein Nein hat einen Preis. Schlüchtern: Mindestens 15 Mio. € garantierte Einnahmen in 15 Jahren, rund 6 Mio. € Kaufpreis über Bodenrichtwert, 50 bis 60 Arbeitsplätze.“",
  "irreführend",
  "Stellt unbelegte Zusagen als sichere Einnahmen dar. Die Garantie steht nicht im veröffentlichten Beschlusstext, der Kaufpreis ist nicht beziffert, ein Betreiber fehlt. Die Kosten eines Ja (CO₂, Stadtbild, Immobilienwerte, städtische Vorleistungen) fehlen.",
  ["Siehe Punkte Einnahmegarantie, Kaufpreis, Arbeitsplätze.",
   "Das Sharepic auf der Seite „Mitmachen“ nennt „rund 20 Mio. € Mehreinnahmen“; hier sind es 15 Mio. plus 6 Mio. Woher die 20 Mio. stammen, ist nicht erklärt."],
  [AB50, FC + ", Mitmachen (Sharepic)"], typ="Werturteil")

p(CH, "Betreiber & Projektierer", "„Die Planung bis zur Entscheidung der Stadt bezahlt der Vorhabenträger.“",
  "braucht Einordnung",
  "Ein Planungskostenvertrag ist Teil der zurückgezogenen Beschlussvorlage, also noch nicht abgeschlossen. Kosten der Stadt (Kanzlei, Verwaltung, Gremien) sind bereits entstanden.",
  ["Amtsblatt 50/2026, Beschlussentwurf Nr. 7: Magistrat soll einen Planungskostenvertrag nach § 11 BauGB verhandeln."],
  [AB50])

# ---------------------------------------------------------------- Kritik
KR = "Kritik"
p(KR, "Verfahren & Transparenz", "„Warum soll eine ordentliche Prüfung gestoppt werden, bevor ihre Ergebnisse vorliegen? Wer die Prüfung stoppt, verhindert diese Antworten.“",
  "irreführend",
  "Rhetorische Frage, die Kritikern Blockade unterstellt. Die Stadt kann ein Vorhaben jederzeit ablehnen, etwa weil es nicht zu Leitbild, Luftkurort und Klimazielen passt. Dafür braucht es kein Gutachten des Vorhabenträgers.",
  ["Kommunale Planungshoheit: Die Stadt ist nicht verpflichtet, einen Bebauungsplan für ein privates Vorhaben aufzustellen (§ 1 Abs. 3 BauGB, kein Anspruch auf Planung).",
   "Die Prüfung kostet die Stadt Geld und Verwaltungskapazität (Kanzlei, Kommission)."],
  ["BauGB § 1 Abs. 3", AB50], typ="Werturteil", standort="beide")

p(KR, "Geld & Gewerbesteuer", "„Andere Ideen, die Einnahmen in dieser Höhe bringen, gibt es bisher nicht.“",
  "irreführend",
  "Unbelegte Pauschalaussage. Die Einnahmen selbst sind nicht gesichert (Betreiber fehlt). Andere Gewerbeansiedlungen auf derselben Fläche werden nicht verglichen.",
  [], [], typ="Werturteil")

p(KR, "Verfahren & Transparenz", "„Methode Offenes als Tatsache: Es heißt, ein wirtschaftlicher Betrieb sei nicht zu erwarten, es drohe „ein unrentables Fehlinvestment“. Eine Zahl oder eine Quelle wird dafür nicht genannt.“",
  "braucht Einordnung",
  "Teilweise berechtigt: Die BI-Aussage „höchstwahrscheinlich unrentabel“ ist eine Einschätzung ohne eigene Rechnung. Umgekehrt stellt die Seite selbst Offenes als Tatsache dar (Einnahmegarantie, Betreiber, 35 %).",
  ["Positionspapier S. 1: „Drohende Investitionsruine … höchstwahrscheinlich unrentabel“.",
   "Empfehlung: Rentabilitätskritik mit Zahlen belegen oder als Einschätzung kennzeichnen."],
  [PP + ", S. 1"], typ="Werturteil")

p(KR, "Verfahren & Transparenz", "„Methode Halbwahrheit: Es heißt, das Kraftwerk verursache viel klimaschädliches CO₂. Nicht erwähnt wird: Das Kraftwerk läuft nur etwa 35 % des Jahres …“",
  "widersprüchlich",
  "Die Planer selbst nannten 188.000 t CO₂ pro Jahr (19.09.2026) bzw. 720.000 t in vier Jahren (Schaubild 9). Diese Zahl berücksichtigt den geplanten Betrieb bereits. Der Vorwurf der Halbwahrheit trifft die Kritik daher nicht.",
  ["„Viel CO₂“ ist mit 188.000 t/Jahr belegt: etwa das Vierfache der Emissionen des Frankfurter Kreuzes (Rechnung der BI)."],
  [ANZ, SB + ", Schaubild 9"], typ="Werturteil")

p(KR, "Verfahren & Transparenz", "„Methode Selektive Wahrnehmung: Erst heißt es, viele Fragen seien noch offen. Dann: „Weitere Informationen benötigen wir gar nicht.“ … In Schlüchtern gab es gleich zu Beginn zwei Informationsveranstaltungen.“",
  "braucht Einordnung",
  "Fundstelle des Zitats nicht genannt. Beide Haltungen schließen sich nicht aus: Man kann offene Fragen benennen und trotzdem schon genug Ausschlussgründe sehen. Zu den Infoabenden siehe Punkt „gleich zu Beginn“.",
  [], [], ["Wo genau steht „Weitere Informationen benötigen wir gar nicht“?"], typ="Werturteil")

# ---------------------------------------------------------------- Mitmachen
p("Mitmachen", "Geld & Gewerbesteuer", "Sharepic „Kraftwerk Schlüchtern, fünf Fakten“: „Rund 20 Mio. € Mehreinnahmen für Schlüchtern. 50 bis 60 Arbeitsplätze. Läuft nur etwa 35 % des Jahres.“",
  "irreführend",
  "Bündelt unbelegte Planwerte als „Fakten“ zum Weiterleiten. Die 20 Mio. € werden nirgends hergeleitet.",
  ["Vermutlich 15 Mio. € Garantie + 6 Mio. € Kaufpreis-Aufschlag ≈ 21 Mio. €. Beide Werte sind unbelegt (siehe dort)."],
  [FC + ", Mitmachen"], typ="Werturteil")

# ---------------------------------------------------------------- Aktuelles
p("Aktuelles", "Wasser", "Meldung 05.12.2026: „Planungsstand Kraftwerk: höchstens 3.000 m³ Wasser pro Jahr.“",
  "braucht Einordnung",
  "Siehe Punkt Wassermenge. Die Meldungen stehen fest im Quelltext; die Meldungs-Datenbank war am 30.12.2026 leer.",
  [], [FC + ", Aktuelles (news_im_Quelltext.json)"], typ="Zahl")

# ---------------------------------------------------------------- Bild „Fiktion / Wirklichkeit“ (Faktencheck-Seite)
BW = "Bild Fiktion/Wirklichkeit"
BILD = "frankcube.de, Faktencheck: Bild „Fiktion / Wirklichkeit“ (fiktion-wirklichkeit.jpg, laut Impressum „Illustrationen“)"
PFW = "Prüfung „Fiktion vs. Wirklichkeit“ der BI, 30.12.2026 (socialmedia-posts/pruefung_fiktion_wirklichkeit/)"
LOGO = "Logo der BI (schwarze Wolken als Symbol für Abgase)"

p(FK, BW, "Bild, linke Seite „FIKTION – Das Schreckensbild“: ✗ „Dichte, braune Rauchwolken“.",
  "irreführend",
  "Die BI hat nie von braunen oder dichten Rauchwolken gesprochen. Das Bild unterstellt eine Aussage, die es so nicht gab, und widerlegt dann diese selbst gebaute Aussage (Strohmann).",
  ["Positionspapier 11.11.2026: Die BI nennt Abgase, Stickoxide und Feinstaub sowie Inversionslagen im Talkessel, aber keinen sichtbaren braunen Rauch.",
   "Einschränkung: Das Logo der BI zeigt schwarze Wolken. Das ist ein Symbol für Abgase und keine Sachbehauptung über sichtbaren Rauch; die Gegenseite kann es aber so lesen.",
   "Richtig ist: Ein Gaskraftwerk erzeugt keinen braunen Rauch. Sichtbar sind allenfalls Wasserdampffahnen bei Kälte, unsichtbar bleiben CO₂ (188.000 t pro Jahr laut Planern) und Stickoxide."],
  [BILD, PP + ", S. 4", LOGO, PFW, ANZ],
  ["Gibt es irgendeine Veröffentlichung der BI mit „braunen Rauchwolken“?"],
  fiktion="„Dichte, braune Rauchwolken“", typ="Fiktion/Fakt")

p(FK, BW, "Bild, linke Seite „FIKTION“: ✗ „Kühlturm“ (im Bild als großer Naturzug-Kühlturm gezeichnet).",
  "korrekt",
  "Ein Kühlturm ist nicht geplant (Trockenkühlung). Hier liegt die BI falsch: Das Positionspapier spricht von „Kühltürmen“ und Industrieschnee. Der riesige Naturzug-Kühlturm im Bild überzeichnet aber auch diese Aussage.",
  ["Positionspapier 11.11.2026, S. 6: „Wasserdampfausstoß der Kühltürme“, „Industrieschnee“.",
   "Schaubild 8 (27.09.2026): Trockenkühlung, an Spitzentagen „adiabatische Unterstützung“ mit bis zu 430 m³ Wasser pro Tag. Verdunstung gibt es also zeitweise, einen Kühlturm nicht.",
   "Empfehlung: Den Punkt im Positionspapier korrigieren (siehe auch Karte „Es sind keine Kühltürme geplant“)."],
  [BILD, PP + ", S. 6", SB + ", Schaubild 8", PFW],
  fiktion="„Kühlturm“", typ="Fiktion/Fakt")

p(FK, BW, "Bild, linke Seite „FIKTION“: ✗ „Betrieb rund um die Uhr“.",
  "widersprüchlich",
  "Die eigenen Unterlagen beschreiben einen Betrieb, der dem sehr nahekommt. Die Einstufung als „Fiktion“ widerspricht dem, was Projektierer und Stadt selbst veröffentlicht haben.",
  ["Schaubild 2 (27.09.2026): Rechnung mit rund 5.750 Betriebsstunden pro Jahr, also rund 65 % des Jahres, nicht 35 %.",
   "Anzeige der Stadt 19.09.2026: Brennstoffzellen laufen rund 80 % der Zeit; Gasmotoren rund 23 Tage im Jahr; Betrieb im Dreischichtsystem.",
   "Brennstoffzellen sind für Dauerbetrieb gebaut; das Rechenzentrum braucht Strom rund um die Uhr.",
   "Die BI spricht von „dauerhafter Lärmbelästigung durch Lüftungsanlagen“ (Positionspapier S. 1). Das ist nahe an „rund um die Uhr“ und durch die Unterlagen gestützt."],
  [BILD, SB + ", Schaubild 2", ANZ, PP + ", S. 1"],
  ["Welche Betriebsstunden gelten: 35 %, 65 % oder 80 %?"],
  fiktion="„Betrieb rund um die Uhr“", typ="Fiktion/Fakt")

p(FK, BW, "Bild, linke Seite „FIKTION“: ✗ „Industrieller Großkomplex“.",
  "irreführend",
  "Nach eigenen Angaben ist es genau das: ein Gebäude von 160 × 90 × 20 m, bis 276 MW Leistung, rund 750 Mio. € Investition, auf einer Fläche, die dafür zum Sondergebiet umgewidmet werden soll. Das als Fiktion zu bezeichnen, verharmlost.",
  ["GNZ 26.08.2026: 160 m lang, 90 m breit, 20 m hoch, Schornsteine bis 60 m, bis 276 MW, 750 Mio. €.",
   "Grundstück: zuletzt vier Flurstücke mit 26.553 m² (Amtsblatt 50/2026).",
   "Die BI schreibt von einem „fossilen Industriekomplex dieser Größe“ (Positionspapier S. 6). Die Aussage stammt also von der BI und ist durch die Maße gedeckt."],
  [BILD, GNZ0826, AB50, PP + ", S. 6"],
  fiktion="„Industrieller Großkomplex“", typ="Fiktion/Fakt")

p(FK, BW, "Bild, linke Seite „FIKTION“: ✗ „Massiver Eingriff ins Landschaftsbild“.",
  "braucht Einordnung",
  "Ob ein Eingriff „massiv“ ist, ist eine Wertung. Die Maße sprechen aber eher für die BI: 160 m Gebäudelänge, 60 m hohe Schornsteine, erhöhte Lage am Stadtrand, rund 650 m bis zu den ersten Wohnstraßen.",
  ["Die BI kritisiert die „Verunstaltung des Stadtbildes unseres Luftkurortes durch 60 Meter hohe Schornsteine“ (Positionspapier S. 1).",
   "Messung der BI (Luftbild DOP20 Hessen, ±50 m): erste Wohnstraßen im Süden ca. 650 m, Elm ca. 1 km.",
   "Eine Sichtbarkeitsanalyse oder Visualisierung von der Stadt aus liegt nicht vor."],
  [BILD, PP + ", S. 1", PFW],
  ["Wird eine Sichtbarkeitsanalyse von mehreren Standorten in der Stadt vorgelegt?"],
  fiktion="„Massiver Eingriff ins Landschaftsbild“", typ="Fiktion/Fakt")

p(FK, BW, "Bild, linke Seite „FIKTION“: ✗ „Gefahr für Gesundheit und Umwelt“.",
  "braucht Einordnung",
  "Dass es Risiken gibt, ist keine Fiktion: Stickoxide im Talkessel, 188.000 t CO₂ pro Jahr, Wasserstoff und Erdgas in großen Mengen. Wie groß die Gefahr ist, muss das Genehmigungsverfahren zeigen. Einzelne Aussagen der BI dazu waren überzogen (Chemiebetrieb, Ammoniak).",
  ["Positionspapier: Stickoxide und Feinstaub bei Inversionslagen, Brände und Explosionen, Wasserstoff „extrem explosiv“.",
   "Grenzwerte (44. BImSchV, TA Luft) müssen eingehalten werden; daraus folgt aber nicht, dass es keine Belastung gibt.",
   "Siehe Karten zu Chemiebetrieb, Harnstofftank und Super-GAU: Dort lag die BI teils daneben."],
  [BILD, PP + ", S. 4–5", ANZ],
  fiktion="„Gefahr für Gesundheit und Umwelt“", typ="Fiktion/Fakt")

p(FK, BW, "Bild, rechte Seite „WIRKLICHKEIT“: ✓ „Geplantes Kraftwerk – modern, effizient und emissionsarm“.",
  "irreführend",
  "„Modern“ und „effizient“ sind Werbeaussagen. „Emissionsarm“ passt nicht zu 188.000 t CO₂ pro Jahr laut Planern und zu Gasmotoren mit Stickoxid-Ausstoß.",
  ["Anzeige der Stadt 19.09.2026: 188.000 t CO₂ pro Jahr.",
   "Schaubilder 27.09.2026: 720.000 t CO₂ in den Gas-Jahren 2030–2033; Null erst ab 2034 mit Wasserstoff, der laut GNZ 16.12.2026 „blau“ sein soll, also aus Erdgas.",
   "Effizienz von Brennstoffzellen ist hoch; die Gasmotoren und eine fehlende Abwärmenutzung senken den Gesamtwert."],
  [BILD, ANZ, SB, GNZ1216],
  typ="Werturteil")

p(FK, BW, "Bild, rechte Seite „WIRKLICHKEIT“: ✓ „Moderne, architektonisch integrierte Fassade“.",
  "unbelegt",
  "Eine Fassadenplanung ist nicht öffentlich. Das Bild ist laut Impressum eine Illustration, keine Planung.",
  ["Impressum frankcube.de: „Die Bilder zu ‚Fiktion und Wirklichkeit‘ sind Illustrationen.“",
   "Die bisher gezeigten Visualisierungen unterscheiden sich (Schornsteinzahl 3 / 1 / 2)."],
  [BILD, FC + ", Impressum", PFW],
  ["Gibt es eine verbindliche Gestaltungsvorgabe im Bebauungsplan?"],
  typ="Werturteil")

p(FK, BW, "Bild, rechte Seite „WIRKLICHKEIT“: ✓ „Gebäudehöhe: ca. 20 m (Umgebungsbebauung: ca. 12 m)“.",
  "braucht Einordnung",
  "Die 20 m decken sich mit früheren Angaben. Weggelassen werden die Länge von 160 m und die Breite von 90 m, also eine Grundfläche von 14.400 m². Die 12 m Umgebungsbebauung sind nicht belegt.",
  ["GNZ 26.08.2026: 160 × 90 × 20 m.",
   "Zum Vergleich: 14.400 m² entsprechen rund zwei Fußballfeldern.",
   "Das Bild zeigt den Baukörper deutlich kürzer, als 160 m im Verhältnis zu 20 m Höhe wären."],
  [BILD, GNZ0826],
  ["Welche Gebäude sind mit „Umgebungsbebauung ca. 12 m“ gemeint?"],
  typ="Zahl")

p(FK, BW, "Bild, rechte Seite „WIRKLICHKEIT“: ✓ „Hocheffiziente Energieerzeugung (≥ 60 % Brennstoffzellen …)“.",
  "widersprüchlich",
  "Der Anteil der Brennstoffzellen wechselt von Veröffentlichung zu Veröffentlichung. „Mindestens 60 %“ ist eine neue, niedrigere Zahl als früher.",
  ["GNZ 26.08.2026: 80 % Brennstoffzellen, 20 % Gas.",
   "Schaubild 3 (27.09.2026): 130 MW von 276 MW = 47 %.",
   "Schaubild 4 (27.09.2026): 182 MW von 254,8 MW = 71 %.",
   "Bild Dezember 2026: „≥ 60 %“."],
  [BILD, GNZ0826, SB + ", Schaubilder 3 und 4", PFW],
  ["Welche Aufteilung gilt verbindlich, und wird sie im Vertrag festgeschrieben?"],
  typ="Zahl")

p(FK, BW, "Bild, rechte Seite „WIRKLICHKEIT“: ✓ „Fügt sich in die Umgebung ein“.",
  "irreführend",
  "Werturteil, das die Maße ausblendet: 160 m Länge, 60 m hohe Schornsteine, Sondergebiet in einem bisherigen Gewerbegebiet. Das Bild erzeugt den Eindruck durch Bildaufbau (Windräder, Bäume, Perspektive), nicht durch Daten.",
  ["Im Bild stehen Windräder direkt hinter dem Kraftwerk. Das nächste Windrad steht rund 3,7 km entfernt und ist vom Standort aus nicht zu sehen.",
   "Die Schornsteinzahl wechselt zwischen den Darstellungen (3 / 1 / 2).",
   "Eine Sichtbarkeitsanalyse fehlt."],
  [BILD, PFW, GNZ0826],
  typ="Werturteil")

p(FK, BW, "Bild, rechte Seite „WIRKLICHKEIT“: „Windpark (Gesamthöhe: ca. 270 m)“ als Größenvergleich hinter dem Kraftwerk.",
  "falsch",
  "Rund um Schlüchtern steht kein Windrad mit 270 m. Die höchste Anlage in Betrieb ist die Vestas V150 bei Elm mit 241 m, die übrigen haben 123 bis 207 m. Selbst die 2026 genehmigten Repowering-Anlagen bei Wallroth erreichen höchstens 250 m. Das nächste Windrad zur Innenstadt (E-115, 207 m) steht rund 3,7 km vom Kraftwerk entfernt. Der überhöhte Vergleich lässt die 60 m hohen Schornsteine kleiner wirken.",
  ["In Betrieb laut Anlagenliste RP Darmstadt (Stand 06/2024): Schlüchtern-Elm 1 × Vestas V150, 241 m (2022); Breitenbach 8 × Enercon E-115, 207 m (Nabe 149 m + 57,5 m Rotorradius = 206,5 m) und 1 × Enercon E-82, 179 bis 180 m (2018); Wallroth/Kressenbach 9 × Vestas V112, 196 m (Nabe 140 m + 56 m, 2015); Vollmerz (Buchonia) REpower 3.2M114, 200 m; ältere Anlagen 123 bis 170 m.",
   "Genehmigt am 30.06.2026 (Repowering Wallroth/Hoher Berg, ersetzt 4 Altanlagen): Vestas V150 mit 241 m und Vestas V162 mit 250 m. Ob schon gebaut, ist offen.",
   "Abstände (Messung der BI): E-115 Breitenbach im Wald westlich der A66, ca. 3,7 km vom Kraftwerk und ca. 1,2 km zu den nächsten Häusern „Auf der Röthe“; vom ersten Haus bis zum nächsten Windrad ca. 1,6 km, das Kraftwerk ist von dort nicht zu sehen.",
   "Angaben der BI (Christian, 31.12.2026) zu Breitenbach und Wallroth II stimmen mit der Liste des RP Darmstadt überein; dort fehlt nur die V150 bei Elm."],
  [BILD, "RP Darmstadt, Windenergieanlagen in Südhessen (Stand 06/2024): https://rp-darmstadt.hessen.de/sites/rp-darmstadt.hessen.de/files/2024-06/windenergieanlagen-1.pdf",
   "RP Darmstadt, öffentliche Bekanntmachung Repowering WP Schlüchtern-Wallroth (Genehmigung 30.06.2026): https://rp-darmstadt.hessen.de/sites/rp-darmstadt.hessen.de/files/2026-07/zoeb_oeb_wp_schluechtern_wallroth_repowering-2026_09_03.pdf",
   "thewindpower.net, Windparks Breitenbach, Schlüchtern-Wallroth, Schlüchtern-Elm", PFW, "Karte vergleich_windrad_kraftwerk_karte.jpg (BI, 30.12.2026)"],
  ["Ist das Repowering Wallroth (250 m) schon gebaut oder in Bau?"],
  typ="Zahl")


SCREENS = Path(__file__).resolve().parent.parent / "app" / "static" / "screens"


def main():
    out = []
    for i, d in enumerate(PUNKTE, 1):
        d = dict(d)
        d["id"] = f"P{i:03d}"
        d["nr"] = i
        d["status"] = "KI bewertet"
        d["notizen"] = []
        d["redaktion"] = None
        d["tags"] = []
        d["ki"][0]["raster"] = raster(i)
        for endung in ("png", "jpg"):
            if (SCREENS / f"{d['id']}.{endung}").exists():
                d["screenshot"] = f"screens/{d['id']}.{endung}"
                if d["bereich"] == "Bild Fiktion/Wirklichkeit" or d["id"] == "P028":
                    d["screenshot_info"] = "frankcube.de/faktencheck, Bild „Fiktion / Wirklichkeit“ (laut Impressum Illustration), Markierung der BI"
                else:
                    d["screenshot_info"] = f"Screenshot frankcube.de, Seite „{d['seite']}“, aufgenommen am 31.12.2026"
        d["quelle_url"] = "https://frankcube.de/" + {
            "Start": "", "Kraftwerk Schlüchtern": "kraftwerk-schluechtern", "Faktencheck": "faktencheck",
            "Rechenzentrum Birstein": "rechenzentrum-birstein", "Chancen": "chancen", "Kritik": "kritik",
            "Mitmachen": "mitmachen", "Aktuelles": "aktuelles"}[d["seite"]]
        out.append(d)
    doc = dict(
        meta=dict(
            titel="Faktencheck frankcube.de",
            quelle="frankcube.de (Frank Cube UG, Argaman Group), Abzug vom 30.12.2026, Planungsstand laut Seite „Dezember 2026“",
            ablage="quellen/Projektierer/Frank_Cube_UG_frankcube.de/versionen/2026-12-30/",
            erstellt=ZEIT,
            hinweis="KI-Ersteinschätzung auf Grundlage der Quellen der BI. Arbeitsgrundlage, keine geprüfte Aussage. Freigabe nur durch die Redaktion.",
        ),
        punkte=out, sets=[],
    )
    ziel = Path(__file__).resolve().parent.parent / "daten" / "behauptungen_seed.json"
    ziel.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(out), "Punkte", Counter(p["ki"][0]["bewertung"] for p in out))


if __name__ == "__main__":
    main()
