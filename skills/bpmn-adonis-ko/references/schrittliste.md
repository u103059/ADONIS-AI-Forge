# Schrittliste

Die Schrittliste beschreibt den ganzen Prozess in Kurzform. IDs, Koordinaten, Namespaces und Empfangsereignisse ergänzt das Werkzeug.

Eine Zeile je Element, streng in zeitlicher Reihenfolge über beide Pools hinweg. Felder mit ` | ` trennen.

| Zeile | Bedeutung |
|---|---|
| `PROZESS \| Name` | Name des Prozesses, erste Zeile |
| `KUNDE \| Lane` | Pool Kunde mit seiner Rolle |
| `ORGANISATION \| Lane \| Lane` | Pool Organisation, je Rolle eine Lane, die erste oben |
| `START \| Lane \| Ereignis` | Startereignis, nur einmal und beim Kunden |
| `AUFGABE \| Lane \| Name \| Typ \| Beschreibung` | Aufgabe mit [Typ](#aufgabentypen) und Pflichtbeschreibung: Bearbeitung und Ergebnis in 1 bis 3 Sätzen |
| `EINGABE \| Dokument` | Dokument, das die AUFGABE direkt darüber verarbeitet |
| `AUSGABE \| Dokument` | Dokument, das die AUFGABE direkt darüber erzeugt oder ändert |
| `NACHRICHT \| Empfängerlane \| Ereignis \| Inhalt` | Nachricht an den anderen Pool, direkt nach der sendenden AUFGABE oder nach SENDEN. Das Empfangsereignis entsteht automatisch, beim ersten Mal als Start der Organisation |
| `SENDEN \| Lane \| Ereignis` | Zwischenereignis, das die NACHRICHT in der nächsten Zeile verschickt, z. B. "Eingangsbestätigung versandt" |
| `FRIST \| Lane \| Ereignis` | Zeitereignis: Der Ablauf wartet hier planmäßig, z. B. "Wartezeit abgelaufen" oder "Abholtermin erreicht" |
| `WECHSEL \| Neue Lane \| Ereignis` | Übergabe an eine andere Lane im selben Pool. Sendet die Aufgabe davor eine NACHRICHT, steht WECHSEL danach |
| `ENDE \| Lane \| Ereignis` | Endereignis des ganzen Pools, genau eines je Pool, nach dem letzten Schritt seiner letzten Lane |

Regeln:

- Lane-Namen überall genau gleich schreiben. Jeder Name kommt nur einmal vor.
- Aufgaben mit Substantiv und Verb benennen ("Antrag prüfen"), Ereignisse mit Objekt und Partizip Perfekt ("Antrag geprüft").
- Jeder Pool macht dort weiter, wo er zuletzt war. Nach einer NACHRICHT kann der sendende Pool weiterarbeiten oder enden.
- Nachrichten gehen von einer AUFGABE aus, höchstens drei, oder von SENDEN, genau eine. Antwortet ein Pool auf eine empfangene Nachricht, braucht er dafür zuerst eine eigene AUFGABE oder SENDEN.
- ENDE steht nicht am Ende jeder Lane. Arbeitet im selben Pool danach noch eine andere Lane, steht dort immer WECHSEL. Beispiel: Nach der Sachbearbeitung zahlt die Zahlstelle aus, also `WECHSEL | Zahlstelle | Zahlung veranlasst` und erst nach der letzten Aufgabe der Zahlstelle `ENDE | Zahlstelle | Wohngeld ausgezahlt`.
- Mindestens eine NACHRICHT in jede Richtung.
- Beginnt die neue Lane mit FRIST oder SENDEN, entfällt WECHSEL.
- FRIST steht nur für eine Wartezeit, die immer eintritt. Was bei Fristversäumnis geschieht, gehört nicht in den Happy Path.
- EINGABE und AUSGABE sind freiwillig, zusammen höchstens vier je AUFGABE. Es gelten die Regeln unter [Dokumente](#dokumente).
- Keine Verzweigungen, keine leeren Felder, jede Zeile ohne Umbruch.

## Aufgabentypen

| Typ | Wann |
|---|---|
| Benutzer | Eine Person arbeitet am Computer, z. B. im Fachverfahren oder Onlineformular |
| Manuell | Eine Person arbeitet ohne Computer, z. B. Akte ablegen, Ortstermin |
| Service | Ein System erledigt den Schritt von selbst |
| Geschäftsregel | Ein System entscheidet oder rechnet nach festen Regeln |
| Senden | Die Aufgabe besteht nur aus dem Versand. Danach folgt eine NACHRICHT |
| Empfangen | Die Aufgabe besteht nur aus dem Empfang. Sie steht direkt nach der NACHRICHT an dieselbe Lane, die dann ohne eigenes Ereignis bei ihr ankommt. Sie sendet selbst nichts und ist nicht der erste Schritt der Organisation |
| Skript | Ein Ablaufsystem führt ein Skript aus, in Fachprozessen selten |
| Einfach | Typ unklar oder nicht wichtig |

Lässt sich der Typ nicht aus den Angaben ableiten, nimm `Einfach` oder nenne den gewählten Typ als Annahme.

## Dokumente

Ein Dokument ist ein Datenobjekt: Eine Aufgabe erzeugt es, eine spätere verarbeitet es.

- **Gleicher Name, gleiches Dokument:** Schreibe es bei der erzeugenden Aufgabe als AUSGABE und bei jeder verarbeitenden als EINGABE, immer genau gleich. Das Werkzeug zeichnet es je Pool nur einmal und verbindet es mit beiden Aufgaben. Liegen sie weit auseinander, zeigt es dasselbe Dokument dort ein zweites Mal.
- **Status:** Ändert eine Aufgabe ein Dokument, bekommt es einen Status in eckigen Klammern, z. B. `EINGABE | Antrag` und `AUSGABE | Antrag [geprüft]`. Spätere Aufgaben verwenden den Namen mit Status.
- **Zwischen den Pools** wandert ein Dokument mit der NACHRICHT. Der andere Pool verwendet es danach als EINGABE unter demselben Namen.
- **Herkunft:** Jede EINGABE entsteht vorher als AUSGABE im selben Pool oder kommt mit einer NACHRICHT.
- **Weglassen:** Dokumente, die keine spätere Aufgabe verwendet und die nicht mit einer NACHRICHT weitergehen, entfallen. Ausnahme ist das Ergebnis des Prozesses.
- Register, Datenbanken und Fachverfahren sind keine Dokumente. Nenne sie in der Beschreibung der Aufgabe.
- Nur Dokumente aufnehmen, die für das Verständnis wichtig sind. Namen höchstens 40 Zeichen.

## Beispiel

```
PROZESS | Parkausweis beantragen
KUNDE | Anwohner
ORGANISATION | Bürgerservice | Sachbearbeitung Verkehr
START | Anwohner | Parkausweis benötigt
AUFGABE | Anwohner | Antrag einreichen | Senden | Der Anwohner reicht den Antrag mit Nachweisen ein. Ergebnis ist der eingereichte Antrag.
AUSGABE | Antrag
NACHRICHT | Bürgerservice | Antrag eingegangen | Antrag mit Nachweisen
AUFGABE | Bürgerservice | Antrag erfassen | Benutzer | Der Bürgerservice erfasst den Antrag im Fachverfahren. Ergebnis ist der erfasste Antrag.
EINGABE | Antrag
AUSGABE | Antrag [erfasst]
WECHSEL | Sachbearbeitung Verkehr | Antrag erfasst
AUFGABE | Sachbearbeitung Verkehr | Anspruch prüfen | Benutzer | Die Sachbearbeitung prüft Wohnsitz und Fahrzeug im Melderegister und im Fachverfahren. Ergebnis ist der bestätigte Anspruch.
EINGABE | Antrag [erfasst]
AUFGABE | Sachbearbeitung Verkehr | Parkausweis versenden | Senden | Die Sachbearbeitung stellt den Parkausweis aus und versendet ihn. Ergebnis ist der versandte Parkausweis.
NACHRICHT | Anwohner | Parkausweis erhalten | Parkausweis
ENDE | Sachbearbeitung Verkehr | Antrag abgeschlossen
ENDE | Anwohner | Parkberechtigung erhalten
```
