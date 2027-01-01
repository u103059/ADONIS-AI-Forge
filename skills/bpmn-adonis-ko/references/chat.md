# Chat-Weg: Modell ohne Codeausführung erstellen

Du schreibst eine kurze Schrittliste. Das fertige KO-Werkzeug erzeugt daraus die BPMN-Datei mit IDs, Koordinaten und Namespaces und zeichnet das Diagramm. Das Werkzeug gibt es in zwei Formen:

- **Funktion (TypingMind-Plugin):** `ko_modell_anzeigen`, falls sie dir zur Verfügung steht
- **Seite:** `ko_werkzeug.html` aus dem Ordner `assets` dieses Skills, die der Nutzer in seinem Browser öffnet

## 1. Schrittliste schreiben

Schreibe sie nach [schrittliste.md](schrittliste.md).

## 2. Ausgeben

**Mit der Funktion `ko_modell_anzeigen`:** Rufe sie mit der vollständigen Schrittliste auf. Diagramm und BPMN-Datei erscheinen dann im Chat.

**Ohne diese Funktion:** Gib die Schrittliste als einen Codeblock aus und dazu diese Anleitung:

1. `ko_werkzeug.html` im Browser öffnen. Die Datei liegt im Skill-Paket im Ordner `assets` und lässt sich immer wieder verwenden.
2. Die Schrittliste einfügen und auf "Diagramm zeichnen" klicken.
3. Auf "BPMN-Datei speichern" klicken.

Die Schrittliste genügt als Ergebnis. Baue das Werkzeug nicht in Canvas, HTML oder Code nach: Ein Nachbau erzeugt keine gültige BPMN-Datei. Auch Mermaid, eigene Skripte und handgeschriebenes BPMN-XML sind auf diesem Weg nicht nötig.

Ergänze in beiden Fällen kurz:

- deine Annahmen
- den Import in ADONIS: **Datei → Importieren → BPMN 2.0 Import**
- dass die Beschreibungen in ADONIS über das Info-Symbol an jeder Aufgabe zu sehen sind

Die Datei entsteht erst im Werkzeug. Sage deshalb nicht, sie sei schon erstellt oder geprüft.

## 3. Korrigieren und ändern

Du siehst das Ergebnis des Werkzeugs nicht. Bitte den Nutzer deshalb, sich zu melden, falls statt des Diagramms eine Fehlermeldung erscheint.

Meldet das Werkzeug einen Fehler, nennt es die Zeile der Schrittliste. Korrigiere sie und gib die vollständige Liste neu aus oder rufe die Funktion erneut auf. Bei Änderungswünschen gehst du genauso vor.
