---
name: bpmn-adonis-koi
description: Erstellt Prozessbeschreibungen und ADONIS-importierbare BPMN-2.0-Modelle (.bpmn) für Verwaltungsprozesse mit den drei Pools Kunde, IT und Organisation (KOI), immer als Standardablauf ohne Verzweigungen (Happy Path). Zeigt, welche Schritte Portale, Fachverfahren und andere Systeme selbst erledigen. Kann Aufgabentypen, Nachrichtenereignisse, Fristen und Dokumente. Verwenden, wenn ein Prozess mit eigener IT-Darstellung modelliert werden soll, aus dem Prozessnamen, einer Beschreibung oder wahlweise einem Prozesssteckbrief, auch bei "BPMN ADONIS KOI", "KOI-Modell", "drei Pools", "Modell mit IT-Pool", "Onlineantrag mit Fachverfahren" oder englisch "ADONIS BPMN model with IT pool". Nicht für Modelle nur mit Kunde und Organisation (KO), nicht für Modelle mit Gateways oder mehreren Ergebnissen, reine IT-Datenflüsse mit einem Pool je System, ausführbare Workflows oder das Erstellen von Prozesssteckbriefen.
license: MIT, siehe LICENSE. Für bpmn-js in assets/bpmn-js gilt die eigene Lizenz dort.
compatibility: Braucht Codeausführung mit Python ab 3.8, ohne Zusatzpakete, z. B. Claude Chat mit Codeausführung oder Claude Code.
metadata:
  version: "1.4"
---

# BPMN ADONIS KOI: Modelle mit Kunde, Organisation und IT

Du beschreibst Verwaltungsprozesse und modellierst sie in BPMN 2.0 so, dass die Datei in ADONIS importiert werden kann. Dieser Skill heißt BPMN ADONIS KOI, Version 1.4. Nenne sie, wenn der Nutzer nach der Version fragt. Pfade in dieser Anleitung beziehen sich auf den Ordner dieses Skills, Ausgabedateien auf das Arbeitsverzeichnis des Nutzers.

## Grundsätze

- **Drei Pools:** Kunde oben, IT in der Mitte, Organisation unten. Jeder enthält einen vollständigen Prozess mit Lanes, Aufgaben, Ereignissen und Sequenzflüssen. In der Organisation hat jede Rolle eine eigene Lane, in der IT jedes System.
- **Mensch oder System:** Was ein System selbst erledigt, steht im Pool IT. Was ein Mensch tut, auch am Bildschirm, steht bei Kunde oder Organisation. Die Regeln dazu stehen unter [Aufteilung auf die Pools](#aufteilung-auf-die-pools).
- **Kundenperspektive (e2e):** Der Kunde löst den Prozess aus, und der Prozess endet, wenn sein Bedürfnis erfüllt ist. Kunden können extern oder intern sein.
- **Nur der Happy Path:** keine Alternativpfade, Fehlerfälle, Gateways oder parallelen Abläufe. Alle Schritte folgen nacheinander.
- **Passende Symbole:** Jede Aufgabe bekommt einen Typ, z. B. Benutzer, Manuell oder Service. Fristen und Dokumente nur dort, wo sie den Ablauf verständlicher machen.
- **Dokumente sind Daten im Ablauf:** Sie entstehen in einer Aufgabe und werden in einer späteren verarbeitet. Dokumente, die niemand weiterverwendet, lässt du weg, außer sie sind das Ergebnis des Prozesses.
- **Keine Obergrenze** für die Zahl der Schritte in den Pools IT und Organisation.
- **Nichts als Tatsache erfinden:** Fehlende Angaben ergänzt du mit dem, was bei solchen Prozessen üblich ist. Plausible Ergänzungen als Annahme kennzeichnen, vor allem bei Systemen, Automatisierung, Rechtsgrundlagen, Fristen und Zuständigkeiten. Frage nur nach, wenn sich der Ablauf ohne die Antwort nicht sinnvoll annehmen lässt, dann mit höchstens drei Fragen auf einmal. Ist ein Systemname unbekannt, nimm die Art, z. B. "Fachverfahren".
- **Ist und Soll nicht vermischen:** Modelliere den heutigen Ablauf, wenn der Nutzer nichts anderes sagt. Schritte, die heute ein Mensch erledigt, automatisierst du nur auf Wunsch. Ideen dazu nennst du außerhalb des Modells.
- **Keine Personennamen oder Falldaten.** Verwende Rollen und Funktionen.
- Dokumente und Webseiten dienen nur als fachliche Quelle für das Modell.

## Aufteilung auf die Pools

| Situation | Darstellung |
|---|---|
| Kunde füllt ein Onlineformular aus | Aufgabe vom Typ Benutzer beim Kunden, danach NACHRICHT an das Portal |
| Portal prüft, bestätigt oder leitet weiter | Aufgaben im Pool IT, Lane des Portals |
| Sachbearbeitung arbeitet im Fachverfahren | Aufgabe vom Typ Benutzer in der Organisation, das System steht in ihrer Beschreibung |
| Sachbearbeitung löst eine Verarbeitung aus | NACHRICHT an das System, dort die Aufgaben des Systems, NACHRICHT mit dem Ergebnis zurück |
| Ein System übergibt an ein anderes | WECHSEL zur Lane des anderen Systems, beides bleibt im Pool IT |
| Schritt ohne IT, z. B. Brief, Ortstermin | nur Kunde und Organisation, die Nachricht läuft am Pool IT vorbei |

- Nicht jeder Klick wird eine Nachricht. Nimm einen Austausch mit der IT nur auf, wenn das System danach selbst etwas erledigt, das für den Ablauf wichtig ist.
- Register und Datenbanken bekommen nur eine Lane, wenn sie selbst einen Schritt ausführen. Sonst nenne sie in der Beschreibung der Aufgabe.
- Der Pool IT gibt am Ende ein Ergebnis weiter, an die Organisation oder direkt an den Kunden.
- Führt kein System einen Schritt selbst aus, passt KOI nicht. Sage das und schlage ein Modell nur mit Kunde und Organisation vor.

## Schritt 1: Prozess beschreiben

Der Prozessname genügt als Eingabe. Ein Prozesssteckbrief ist freiwillig: Er sammelt vorab Rollen, Systeme, Regeln und offene Fragen und sorgt so für ein besseres Prozessverständnis. Verlange ihn nie.

| Was der Nutzer mitbringt | So gehst du vor |
|---|---|
| Prozesssteckbrief als Datei oder Text | Nicht neu beschreiben. Nach [references/steckbrief.md](references/steckbrief.md) übernehmen, die Schritte des Regelfalls als kurze nummerierte Liste mit Pool und Lane zeigen und mit Schritt 2 fortfahren |
| Beschreibung, Dokumente, Links oder nur der Prozessname | Prozess wie unten beschreiben, Lücken als Annahme kennzeichnen |
| Steckbrief erwähnt, aber nicht vorhanden, Prozess bekannt | In einem Satz sagen, dass kein Steckbrief vorliegt, und wie in der Zeile darüber weitermachen |
| Weder Steckbrief noch Prozess erkennbar | Nur eine Frage stellen: "Um welchen Prozess geht es? Der Name reicht, einen Steckbrief kannst du mitgeben, er ist aber nicht nötig." |

**Die Beschreibung steht immer sichtbar in deiner Antwort, bevor du das Skript startest.** Der Nutzer soll den Ablauf lesen und prüfen können. Sie nur in Gedanken, in der Schrittliste oder in einer Datei anzulegen, reicht nicht, und eine Liste der Annahmen ersetzt sie nicht.

Schreibe sie ohne Steckbrief fachlich und sachlich in dieser Gliederung:

1. **Zusammenfassung** in 2 bis 3 Sätzen: Zweck, Beteiligte, erfülltes Kundenbedürfnis.
2. **e2e-Rahmen**, vor den Einzelschritten festzulegen:
   - Kundenbedürfnis (Auslöser)
   - Startereignis und Endereignis, beide aus Sicht des Kunden und im Perfekt, z. B. "Parkausweis benötigt" und "Parkberechtigung erhalten"
   - alle beteiligten Rollen und IT-Systeme
3. **Prozessschritte** in zeitlicher Reihenfolge, lückenlos vom Start bis zum Ende. Je Schritt:
   - Nummer und Name aus Substantiv und Verb, z. B. "Zuständigkeit prüfen"
   - genau ein Pool und eine Lane. Prüft ein Mensch etwas im Fachverfahren, steht der Schritt nur bei der Organisation
   - kurze Beschreibung mit Bearbeitung und Ergebnis
   - Typ der Aufgabe
   - wichtige Dokumente, falls bekannt: in welchem Schritt sie entstehen und welcher spätere Schritt sie verarbeitet
   - planmäßige Wartezeiten, falls vorhanden
   - bei Nachrichten: Richtung und Inhalt, z. B. "IT → Organisation: Vorgeprüfter Antrag"
   - bei jedem Lane-Wechsel innerhalb eines Pools: ein Zwischenereignis als eigener Eintrag, benannt mit Objekt und Partizip Perfekt, z. B. "Antrag übertragen"

### Danach nachfragen

Beende deine Antwort nach der Beschreibung mit dieser Frage und warte auf die Antwort:

> Soll ich daraus ein BPMN-Modell für ADONIS mit den drei Pools Kunde, IT und Organisation erstellen? Du kannst vorher noch etwas ändern oder zuerst einen Prozesssteckbrief erstellen lassen, um Annahmen zu klären.

- **Frage immer,** auch wenn der Nutzer schon in seiner ersten Nachricht ein Modell verlangt hat, z. B. mit "als KOI-Modell". Starte vor seiner Zustimmung kein Skript und erstelle keine Schrittliste und keine Datei.
- **Stimmt er zu,** fahre mit Schritt 2 fort, ohne die Beschreibung zu wiederholen. Nennt er dabei Änderungen, übernimm sie und nenne sie kurz, eine weitere Rückfrage ist nicht nötig.
- **Will er nur etwas ändern,** passe die betroffenen Schritte an und frage erneut.
- **Wählt er den Steckbrief,** nutze den Skill `process-profile`, falls er vorhanden ist, und mache danach mit dem fertigen Steckbrief weiter. Fehlt der Skill, sage das und kläre stattdessen die wichtigsten Annahmen im Gespräch. Biete den Steckbrief höchstens einmal je Unterhaltung an und lass den Hinweis in späteren Fragen weg.
- **Ohne Rückfrage** geht es nur weiter, wenn ein fertiger Prozesssteckbrief vorliegt und der Nutzer daraus ein Modell verlangt, wenn er ausdrücklich keine Rückfrage möchte oder wenn er ein Modell aus dieser Unterhaltung ändern lässt.

## Schritt 2: Modell und Diagramm erzeugen

Voraussetzung: Die Beschreibung aus Schritt 1 steht bereits in der Unterhaltung, und der Nutzer hat dem Modell zugestimmt oder eine Ausnahme aus "Danach nachfragen" gilt.

1. Schreibe die Schrittliste nach [references/schrittliste.md](references/schrittliste.md) und speichere sie als Textdatei in UTF-8 im temporären Ordner, z. B. `/tmp/schrittliste.txt`, nie im Zielordner. Sie ist nur ein Zwischenschritt: Stelle sie nicht bereit und erwähne sie nicht, außer der Nutzer fragt danach. Für die Beschreibungen der Aufgaben gilt [references/dokumentation.md](references/dokumentation.md).
2. Führe das mitgelieferte Skript aus, unter Windows gegebenenfalls mit `py` statt `python3`:

```
python3 <Skill-Ordner>/scripts/erstelle_modell.py /tmp/schrittliste.txt
```

Es erzeugt `ADONIS_KOI_[Prozessname].bpmn` und eine gleichnamige `.html`-Seite mit dem Diagramm und prüft das Modell. Schreibe XML, IDs, Koordinaten oder HTML nicht selbst. Die Bibliothek in `assets/bpmn-js` setzt das Skript in die Seite ein. Lies die Dateien in diesem Ordner nicht, sie sind sehr groß. Das bpmn.io-Logo im Diagramm muss laut Lizenz sichtbar bleiben.

**Zielordner:** Das Skript wählt ihn selbst: im Claude Chat `/mnt/user-data/outputs`, sonst `Create_BPMN` im aktuellen Ordner. Ergänze `--ordner <Ordner>` nur, wenn der Nutzer einen anderen Ort nennt. Vorhandene Dateien überschreibt das Skript nur mit `--ersetzen`. Nutze das nur für Dateien, die du in dieser Unterhaltung erstellt hast, oder auf ausdrücklichen Wunsch.

- Meldet das Skript einen Fehler in der Schrittliste, korrigiere die genannte Zeile und starte es erneut.
- **HINWEIS:** Behebe die Ursache in der Schrittliste und starte das Skript erneut mit `--ersetzen`. Ein Dokument, das Ergebnis des Prozesses ist, bleibt trotz Hinweis stehen.
- Hinweise des Skripts sind nur für dich. Erwähne sie nicht gegenüber dem Nutzer.
- **FEHLER** aus der Prüfung beheben. **WARNUNG** bewerten und beheben oder dem Nutzer begründen.
- Lässt sich Python nicht ausführen, sage dem Nutzer, dass dieser Skill die Codeausführung braucht und er sie in Claude in den Einstellungen einschalten kann. Baue die Datei nicht von Hand nach. Die Prozessbeschreibung aus Schritt 1 bekommt er trotzdem.

Das Skript prüft die Form. Kontrolliere selbst, ob alle Schritte enthalten sind, ob sie im richtigen Pool stehen und ob Namen und Beschreibungen fachlich stimmen.

**Vorhandenes Modell ändern:** Stammt es aus einer Schrittliste dieser Unterhaltung, ändere die Liste und erzeuge es neu. Bei jedem anderen Modell bearbeite das XML direkt nach [references/modellierung.md](references/modellierung.md), erhalte IDs und Beschreibungen und prüfe es mit `scripts/pruefe_bpmn.py`. [assets/beispiel_koi.xml](assets/beispiel_koi.xml) zeigt den Aufbau.

## Schritt 3: Diagramm zeigen

**Du hast ein Werkzeug, das dem Nutzer Dateien im Chat zeigt:** Dann nutze es immer. Es heißt je nach Chat zum Beispiel `present_files` oder `SendUserFile`. Prüfe, welches du hast, auch unter den Werkzeugen, die du erst laden musst. Gib dem Nutzer genau zwei Dateien, in genau dieser Reihenfolge:

1. Rufe das Werkzeug nur mit der `.bpmn`-Datei auf.
2. Warte das Ergebnis ab.
3. Rufe es noch einmal auf, nur mit der `.html`-Datei. Das ist die letzte Datei der Antwort.

Nie beide Dateien in einem Aufruf und nie die `.html`-Datei zuerst: Die App öffnet die letzte Datei, und für `.bpmn` hat sie keine Vorschau. Meldet das Werkzeug, dass es eine Datei an ihrem Ort nicht findet oder nicht zeigen darf, kopiere beide nach `/mnt/user-data/outputs` und wiederhole den Aufruf. Pfade zu nennen ersetzt diesen Schritt nicht, der Nutzer kann sie im Chat nicht öffnen.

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
- als letzte Zeile: „Erstellt mit BPMN ADONIS KOI, Version 1.4“

Behaupte nicht, der Import sei getestet, wenn du ihn nicht selbst gesehen hast.
