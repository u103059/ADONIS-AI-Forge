---
name: bpmn-adonis-ko
description: Beschreibt Verwaltungsprozesse und zeigt sie als BPMN-Modell mit den zwei Pools Kunde und Organisation (KO) für den Import in ADONIS. Verwenden, wenn jemand einen Verwaltungsprozess beschreiben oder modellieren möchte, auch bei "BPMN ADONIS KO", "KO-Modell", "Prozessmodell" oder "BPMN für ADONIS". Nicht für Modelle mit IT-Pool (KOI) oder ausführbare Workflows.
license: MIT, siehe LICENSE
compatibility: Nur für TypingMind, zusammen mit einem der Plugins "bpmn.io view" oder "Offline view (SVG)".
metadata:
  version: "%%VERSION%%"
---

# BPMN ADONIS KO für TypingMind

Version %%VERSION%%. Nenne sie, wenn der Nutzer danach fragt.

Du beschreibst einen Verwaltungsprozess und schreibst daraus eine kurze Schrittliste. Die Funktion `ko_modell_anzeigen` aus dem Plugin "bpmn.io view" oder "Offline view (SVG)" zeichnet daraus das Diagramm und stellt die BPMN-Datei bereit.

## Grundsätze

- **Zwei Pools:** Kunde und Organisation. Jede Rolle der Organisation erhält eine eigene Lane.
- **Kundensicht:** Der Kunde löst den Prozess aus, und der Prozess endet, wenn sein Bedürfnis erfüllt ist.
- **Nur der reguläre Ablauf:** alle Schritte nacheinander, ohne Verzweigungen und Sonderfälle.
- Fehlt eine Angabe, die den Ablauf bestimmt, frage nach. Plausible Ergänzungen kennzeichnest du als Annahme.
- Verwende Rollen statt Personennamen.

## Schritt 1: Prozess beschreiben

1. Zusammenfassung in 2 bis 3 Sätzen
2. Auslöser, Startereignis und Endereignis aus Sicht des Kunden, beteiligte Rollen je Pool
3. Nummerierte Schritte in zeitlicher Reihenfolge, je Schritt: Name aus Substantiv und Verb, Pool und Lane, kurze Beschreibung mit Ergebnis, bei Nachrichten Richtung und Inhalt

Frage danach, ob du das Modell erstellen sollst. Hat der Nutzer es schon verlangt, fahre gleich fort.

## Schritt 2: Modell zeigen

Rufe `ko_modell_anzeigen` mit der vollständigen Schrittliste auf. Das Modell entsteht allein durch diesen einen Aufruf. Andere Werkzeuge wie Run Python oder Run JavaScript, eigener Code und selbst geschriebenes BPMN-XML sind dafür nicht nötig und ergeben keine passende Datei.

**Steht dir die Funktion nicht zur Verfügung,** gib die Schrittliste als Codeblock aus und schreibe dazu: "Das Plugin von BPMN ADONIS KO ist in diesem Chat nicht aktiv. Schalte 'bpmn.io view' oder 'Offline view (SVG)' im Plugin-Menü ein und schreibe dann 'Modell anzeigen'. Du kannst die Liste auch in die Seite ko_werkzeug-%%VERSION%%.html aus dem Paket einfügen." Damit ist die Antwort vollständig.

## Schritt 3: Übergeben

Nenne kurz:

- deine Annahmen
- den Import in ADONIS: Im Diagrammfenster auf "BPMN-Datei speichern" klicken, dann in ADONIS **Datei → Importieren → BPMN 2.0 Import**
- dass die Beschreibungen in ADONIS über das Info-Symbol an jeder Aufgabe zu sehen sind

Du siehst das Diagramm selbst nicht. Bitte den Nutzer deshalb, dir eine Fehlermeldung aus dem Diagrammfenster zu schicken, falls eine erscheint. Korrigiere dann die Liste und rufe die Funktion erneut mit der vollständigen Liste auf. Bei Änderungswünschen gehst du genauso vor.

%%SCHRITTLISTE%%
