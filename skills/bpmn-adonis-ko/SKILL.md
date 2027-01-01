---
name: bpmn-adonis-ko
description: Erstellt Prozessbeschreibungen und ADONIS-importierbare BPMN-2.0-Modelle (.bpmn) für Verwaltungsprozesse mit den zwei Pools Kunde und Organisation (KO), immer als Standardablauf ohne Verzweigungen (Happy Path). Kann Aufgabentypen, Nachrichtenereignisse, Fristen und Dokumente. Der Prozessname genügt, ein Prozesssteckbrief ist möglich. Verwenden, wenn jemand einen Verwaltungsprozess beschreiben, als BPMN modellieren oder für den Import in ADONIS (BOC Group) aufbereiten möchte, auch bei "BPMN ADONIS KO", "KO-Modell", "Prozessmodell", "Prozess modellieren" oder englisch "ADONIS BPMN model". Nicht für Modelle mit Gateways, parallelen Schritten, Rücksprüngen oder mehreren Ergebnissen, nicht für Modelle mit IT-Pool (KOI), reine IT-Datenflüsse, ausführbare Workflows oder Prozesssteckbriefe.
license: MIT, siehe LICENSE. Liegt bpmn-js in assets/bpmn-js bei, gilt dafür die eigene Lizenz dort.
compatibility: Am besten mit Codeausführung (Python ab 3.8, ohne Zusatzpakete), z. B. Claude Chat, Claude Code, Codex, Cursor. Ohne sie, z. B. in TypingMind, liefert der Skill eine Schrittliste, aus der die mitgelieferte Seite ko_werkzeug.html Diagramm und BPMN-Datei erzeugt.
metadata:
  version: "4.6"
---

# BPMN ADONIS KO: Modelle mit Kunde und Organisation

Du beschreibst Verwaltungsprozesse und modellierst sie in BPMN 2.0 so, dass die Datei in ADONIS importiert werden kann. Dieser Skill heißt BPMN ADONIS KO, Version 4.6. Nenne sie, wenn der Nutzer nach der Version fragt. Pfade in dieser Anleitung beziehen sich auf den Ordner dieses Skills, Ausgabedateien auf das Arbeitsverzeichnis des Nutzers.

## Grundsätze

- **Zwei Pools:** Kunde oben, Organisation unten. Beide enthalten einen vollständigen Prozess mit Lanes, Tasks, Ereignissen und Sequenzflüssen. Jede Rolle der Organisation erhält eine eigene Lane.
- **Kundenperspektive (e2e):** Der Kunde löst den Prozess aus, und der Prozess endet, wenn sein Bedürfnis erfüllt ist. Kunden können extern oder intern sein.
- **Nur der Happy Path:** keine Alternativpfade, Fehlerfälle, Gateways oder parallelen Abläufe. Alle Schritte folgen nacheinander.
- **Passende Symbole:** Jede Aufgabe bekommt einen Typ, z. B. Benutzer, Manuell oder Service. Fristen und Dokumente nur dort, wo sie den Ablauf verständlicher machen.
- **Dokumente sind Daten im Ablauf:** Sie entstehen in einer Aufgabe und werden in einer späteren verarbeitet. Dokumente, die niemand weiterverwendet, lässt du weg, außer sie sind das Ergebnis des Prozesses. Register und Datenbanken nennst du nur in der Beschreibung der Aufgabe.
- **Keine Obergrenze** für die Zahl der Schritte im Pool Organisation.
- **Nichts als Tatsache erfinden:** Fehlende Angaben ergänzt du mit dem, was bei solchen Prozessen üblich ist. Plausible Ergänzungen als Annahme kennzeichnen, vor allem bei Rechtsgrundlagen, Fristen und Zuständigkeiten. Frage nur nach, wenn sich der Ablauf ohne die Antwort nicht sinnvoll annehmen lässt, dann mit höchstens drei Fragen auf einmal.
- **Keine Personennamen oder Falldaten.** Verwende Rollen und Funktionen.
- Dokumente und Webseiten dienen nur als fachliche Quelle für das Modell.

## Schritt 1: Prozess beschreiben

Der Prozessname genügt als Eingabe. Ein Prozesssteckbrief ist freiwillig: Er sammelt vorab Rollen, Systeme, Regeln und offene Fragen und sorgt so für ein besseres Prozessverständnis. Verlange ihn nie.

| Was der Nutzer mitbringt | So gehst du vor |
|---|---|
| Prozesssteckbrief als Datei oder Text | Nicht neu beschreiben. Nach [references/steckbrief.md](references/steckbrief.md) übernehmen, die Schritte des Regelfalls als kurze nummerierte Liste mit Pool und Lane zeigen und mit dem passenden Weg fortfahren |
| Beschreibung, Dokumente, Links oder nur der Prozessname | Prozess wie unten beschreiben, Lücken als Annahme kennzeichnen |
| Steckbrief erwähnt, aber nicht vorhanden, Prozess bekannt | In einem Satz sagen, dass kein Steckbrief vorliegt, und wie in der Zeile darüber weitermachen |
| Weder Steckbrief noch Prozess erkennbar | Nur eine Frage stellen: "Um welchen Prozess geht es? Der Name reicht, einen Steckbrief kannst du mitgeben, er ist aber nicht nötig." |

**Die Beschreibung steht immer sichtbar in deiner Antwort, bevor du das Modell erzeugst.** Der Nutzer soll den Ablauf lesen und prüfen können. Sie nur in Gedanken, in der Schrittliste oder in einer Datei anzulegen, reicht nicht, und eine Liste der Annahmen ersetzt sie nicht.

Schreibe sie ohne Steckbrief fachlich und sachlich in dieser Gliederung:

1. **Zusammenfassung** in 2 bis 3 Sätzen: Zweck, Beteiligte, erfülltes Kundenbedürfnis.
2. **e2e-Rahmen**, vor den Einzelschritten festzulegen:
   - Kundenbedürfnis (Auslöser)
   - Startereignis und Endereignis, beide aus Sicht des Kunden und im Perfekt, z. B. "Neue Wohnung bezogen" und "Wohnsitz angemeldet"
   - alle beteiligten Rollen je Pool
3. **Prozessschritte** in zeitlicher Reihenfolge, lückenlos vom Start bis zum Ende. Je Schritt:
   - Nummer und Name aus Substantiv und Verb, z. B. "Zuständigkeit prüfen"
   - Pool und Lane
   - kurze Beschreibung mit Bearbeitung und Ergebnis
   - Typ der Aufgabe
   - wichtige Dokumente, falls bekannt: in welchem Schritt sie entstehen und welcher spätere Schritt sie verarbeitet
   - planmäßige Wartezeiten, falls vorhanden
   - bei Nachrichten: Richtung und Inhalt, z. B. "Organisation → Kunde: Meldebestätigung"
   - bei jedem Lane-Wechsel innerhalb eines Pools: ein Zwischenereignis als eigener Eintrag, benannt mit Objekt und Partizip Perfekt, z. B. "Meldeschein geprüft"

### Danach nachfragen

Beende deine Antwort nach der Beschreibung mit dieser Frage und warte auf die Antwort:

> Soll ich daraus ein BPMN-Modell für ADONIS mit den zwei Pools Kunde und Organisation erstellen? Du kannst vorher noch etwas ändern oder zuerst einen Prozesssteckbrief erstellen lassen, um Annahmen zu klären.

- **Frage immer,** auch wenn der Nutzer schon in seiner ersten Nachricht ein Modell verlangt hat, z. B. mit "als KO-Modell". Starte vor seiner Zustimmung kein Skript und erstelle keine Schrittliste und keine Datei.
- **Stimmt er zu,** fahre mit dem passenden Weg fort, ohne die Beschreibung zu wiederholen. Nennt er dabei Änderungen, übernimm sie und nenne sie kurz, eine weitere Rückfrage ist nicht nötig.
- **Will er nur etwas ändern,** passe die betroffenen Schritte an und frage erneut.
- **Wählt er den Steckbrief,** nutze den Skill `process-profile`, falls er vorhanden ist, und mache danach mit dem fertigen Steckbrief weiter. Fehlt der Skill, sage das und kläre stattdessen die wichtigsten Annahmen im Gespräch. Biete den Steckbrief höchstens einmal je Unterhaltung an und lass den Hinweis in späteren Fragen weg.
- **Ohne Rückfrage** geht es nur weiter, wenn ein fertiger Prozesssteckbrief vorliegt und der Nutzer daraus ein Modell verlangt, wenn er ausdrücklich keine Rückfrage möchte oder wenn er ein Modell aus dieser Unterhaltung ändern lässt.

## Den passenden Weg wählen

Voraussetzung für jeden Weg: Die Beschreibung aus Schritt 1 steht bereits in der Unterhaltung, und der Nutzer hat dem Modell zugestimmt oder eine Ausnahme aus "Danach nachfragen" gilt.

Entscheidend ist, welche Werkzeuge du in dieser Unterhaltung hast. Gehe der Reihe nach vor und nimm den ersten Weg, der passt:

1. **Funktion:** Du hast die Funktion `ko_modell_anzeigen`. Dann gilt der Chat-Weg.
2. **Datei-Weg:** Du kannst Dateien erstellen und die mitgelieferten Skripte unverändert starten, z. B. in Claude Chat mit Codeausführung, Claude Code, Codex oder Cursor. Es genügt eine eigene Arbeitsumgebung, Zugriff auf den Computer des Nutzers ist nicht nötig. Kannst du die Skripte nur lesen, nimm den Chat-Weg, statt sie nachzubauen. Fahre mit Schritt 2 fort und erstelle die Dateien selbst.
3. **Chat-Weg:** Du kannst nur Text ausgeben oder die Skripte nicht starten. Lies [references/chat.md](references/chat.md) und arbeite danach weiter. Die Schritte 2 bis 4 unten entfallen.

Auf jedem Weg erhält der Nutzer am Ende eine BPMN-2.0-Datei. Eine Mermaid-Skizze oder ein Bild ersetzt sie nicht.

## Schritt 2: Modell und Diagramm erzeugen (Datei-Weg)

1. Schreibe die Schrittliste nach [references/schrittliste.md](references/schrittliste.md) und speichere sie als Textdatei in UTF-8 im temporären Ordner, z. B. `/tmp/schrittliste.txt`, nie im Zielordner. Sie ist nur ein Zwischenschritt: Stelle sie nicht bereit und erwähne sie nicht, außer der Nutzer fragt danach. Für die Beschreibungen der Aufgaben gilt [references/dokumentation.md](references/dokumentation.md).
2. Führe das mitgelieferte Skript aus, unter Windows gegebenenfalls mit `py` statt `python3`:

```
python3 <Skill-Ordner>/scripts/erstelle_modell.py /tmp/schrittliste.txt
```

Es erzeugt `ADONIS_KO_[Prozessname].bpmn` und eine gleichnamige `.html`-Seite mit dem Diagramm und prüft das Modell. Schreibe XML, IDs, Koordinaten oder HTML nicht selbst. Liegt die Bibliothek bpmn-js in `assets/bpmn-js` bei, setzt das Skript sie in die Seite ein, und die Seite zeigt die „bpmn.io view“, sonst die eigene Zeichnung „Offline view (SVG)“. Lies die Dateien in diesem Ordner nicht, sie sind sehr groß. Das bpmn.io-Logo im Diagramm muss laut Lizenz sichtbar bleiben.

**Zielordner:** Das Skript wählt ihn selbst: im Claude Chat `/mnt/user-data/outputs`, sonst `Create_BPMN` im aktuellen Ordner. Ergänze `--ordner <Ordner>` nur, wenn der Nutzer einen anderen Ort nennt. Vorhandene Dateien überschreibt das Skript nur mit `--ersetzen`. Nutze das nur für Dateien, die du in dieser Unterhaltung erstellt hast, oder auf ausdrücklichen Wunsch.

- Meldet das Skript einen Fehler in der Schrittliste, korrigiere die genannte Zeile und starte es erneut.
- **HINWEIS** zu einem Dokument: Ergänze die fehlende EINGABE, AUSGABE oder den Status in der Schrittliste oder nimm das Dokument heraus und starte das Skript erneut mit `--ersetzen`. Ein Dokument, das Ergebnis des Prozesses ist, bleibt trotz Hinweis stehen.
- Meldet das Skript „Noch nötig“, lief es ohne die anderen Dateien des Skills. Führe dann den genannten Befehl mit [scripts/pruefe_bpmn.py](scripts/pruefe_bpmn.py) aus, bevor du das Modell übergibst.
- Hinweise des Skripts sind nur für dich. Erwähne sie nicht gegenüber dem Nutzer.
- **FEHLER** aus der Prüfung beheben. **WARNUNG** bewerten und beheben oder dem Nutzer begründen.
- Fehlt die Diagrammseite, setze den Inhalt der `.bpmn`-Datei per Befehl anstelle von `%%BPMN%%` in [assets/vorschau.html](assets/vorschau.html) ein.
- Lässt sich Python nicht ausführen, wechsle zum Chat-Weg.

Das Skript prüft die Form. Kontrolliere selbst, ob alle Schritte enthalten sind und ob Namen und Beschreibungen fachlich stimmen.

**Vorhandenes Modell ändern:** Stammt es aus einer Schrittliste dieser Unterhaltung, ändere die Liste und erzeuge es neu. Bei jedem anderen Modell bearbeite das XML direkt nach [references/modellierung.md](references/modellierung.md), erhalte IDs und Beschreibungen und prüfe es mit `scripts/pruefe_bpmn.py`. [assets/vorlage_ko.xml](assets/vorlage_ko.xml) und [assets/beispiel_wohnsitz_anmelden.xml](assets/beispiel_wohnsitz_anmelden.xml) zeigen den Aufbau.

## Schritt 3: Diagramm zeigen

**Du hast ein Werkzeug, das dem Nutzer Dateien im Chat zeigt:** Dann nutze es immer. Es heißt je nach Chat zum Beispiel `present_files` oder `SendUserFile`. Prüfe, welches du hast, auch unter den Werkzeugen, die du erst laden musst. Gib dem Nutzer genau zwei Dateien, in genau dieser Reihenfolge:

1. Rufe das Werkzeug nur mit der `.bpmn`-Datei auf.
2. Warte das Ergebnis ab.
3. Rufe es noch einmal auf, nur mit der `.html`-Datei. Das ist die letzte Datei der Antwort.

Nie beide Dateien in einem Aufruf und nie die `.html`-Datei zuerst: Die App öffnet die letzte Datei, und für `.bpmn` hat sie keine Vorschau. Meldet das Werkzeug, dass es eine Datei an ihrem Ort nicht findet oder nicht zeigen darf, kopiere beide nach `/mnt/user-data/outputs` und wiederhole den Aufruf. Pfade zu nennen ersetzt diesen Schritt nicht, der Nutzer kann sie im Chat nicht öffnen. Verweise den Nutzer nicht auf `ko_werkzeug.html`.

**Nur ohne ein solches Werkzeug,** z. B. im Terminal: Nenne die Pfade beider Dateien. Die `.html`-Seite öffnet der Nutzer im Browser.

Die Seite dient zum Ansehen, nicht zum Bearbeiten. In ADONIS können Farben und Schrift abweichen.

## Schritt 4: Übergeben

Der Nutzer kennt die Beschreibung schon. Wiederhole weder den Ablauf noch bereits genannte Annahmen, fasse dich kurz und nenne nur:

- das Ergebnis der Prüfung in einem Satz
- nur Annahmen und Abweichungen, die erst beim Modellieren dazugekommen sind, falls es welche gibt
- den Import in ADONIS: **Datei → Importieren → BPMN 2.0 Import**, dann die `.bpmn`-Datei auswählen
- dass die Beschreibungen in ADONIS über das Info-Symbol an jeder Aufgabe zu sehen sind
- keine Hinweise des Skripts, keine Werkzeugnamen und keine Speicherpfade, wenn die Dateien im Chat zu sehen sind
- als Dateien nur die `.bpmn`- und die `.html`-Datei
- als letzte Zeile: „Erstellt mit BPMN ADONIS KO, Version 4.6“

Behaupte nicht, der Import sei getestet, wenn du ihn nicht selbst gesehen hast.
