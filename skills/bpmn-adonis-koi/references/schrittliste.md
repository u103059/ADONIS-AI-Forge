# Schrittliste

Die Schrittliste beschreibt den ganzen Prozess in Kurzform. IDs, Koordinaten, Namespaces und Empfangsereignisse ergänzt das Werkzeug.

Eine Zeile je Element, streng in zeitlicher Reihenfolge über alle drei Pools hinweg. Felder mit ` | ` trennen.

| Zeile | Bedeutung |
|---|---|
| `PROZESS \| Name` | Name des Prozesses, erste Zeile |
| `KUNDE \| Lane` | Pool Kunde mit seiner Rolle |
| `IT \| Lane \| Lane` | Pool IT, je System eine Lane, z. B. Online-Portal und Fachverfahren |
| `ORGANISATION \| Lane \| Lane` | Pool Organisation, je Rolle eine Lane, die erste oben |
| `START \| Lane \| Ereignis` | Startereignis, nur einmal und beim Kunden |
| `AUFGABE \| Lane \| Name \| Typ \| Beschreibung` | Aufgabe mit [Typ](#aufgabentypen) und Pflichtbeschreibung: Bearbeitung und Ergebnis in 1 bis 3 Sätzen |
| `EINGABE \| Dokument` | Dokument, das die AUFGABE direkt darüber verarbeitet |
| `AUSGABE \| Dokument` | Dokument, das die AUFGABE direkt darüber erzeugt oder ändert |
| `NACHRICHT \| Empfängerlane \| Ereignis \| Inhalt` | Nachricht an einen anderen Pool, direkt nach der sendenden AUFGABE oder nach SENDEN. Das Empfangsereignis entsteht automatisch, beim ersten Mal als Start von IT oder Organisation |
| `SENDEN \| Lane \| Ereignis` | Zwischenereignis, das die NACHRICHT in der nächsten Zeile verschickt, z. B. "Eingangsbestätigung versandt" |
| `FRIST \| Lane \| Ereignis` | Zeitereignis: Der Ablauf wartet hier planmäßig, z. B. "Wartezeit abgelaufen" oder "Abholtermin erreicht" |
| `WECHSEL \| Neue Lane \| Ereignis` | Übergabe an eine andere Lane im selben Pool. Sendet die Aufgabe davor eine NACHRICHT, steht WECHSEL danach |
| `ENDE \| Lane \| Ereignis` | Endereignis des ganzen Pools, genau eines je Pool, nach dem letzten Schritt seiner letzten Lane |

Regeln:

- Lane-Namen überall genau gleich schreiben. Jeder Name kommt nur einmal vor.
- Aufgaben mit Substantiv und Verb benennen ("Antrag prüfen"), Ereignisse mit Objekt und Partizip Perfekt ("Antrag geprüft").
- Jeder Pool macht dort weiter, wo er zuletzt war. Nach einer NACHRICHT kann der sendende Pool weiterarbeiten oder enden.
- **Absender** einer NACHRICHT ist die letzte AUFGABE oder SENDEN-Zeile darüber, die nicht im Pool des Empfängers liegt. Deshalb steht die NACHRICHT immer direkt hinter ihrem Absender, bevor ein anderer Pool weiterarbeitet.
- Nachrichten gehen von einer AUFGABE aus, höchstens drei, oder von SENDEN, genau eine. Antwortet ein Pool auf eine empfangene Nachricht, braucht er dafür zuerst eine eigene AUFGABE oder SENDEN.
- ENDE steht nicht am Ende jeder Lane. Arbeitet im selben Pool danach noch eine andere Lane, steht dort immer WECHSEL. Beispiel: Nach der Sachbearbeitung zahlt die Zahlstelle aus, also `WECHSEL | Zahlstelle | Zahlung veranlasst` und erst nach der letzten Aufgabe der Zahlstelle `ENDE | Zahlstelle | Wohngeld ausgezahlt`.
- IT und Organisation beginnen jeweils mit einer NACHRICHT. Der Kunde erhält mindestens eine, und auch IT und Organisation geben ihr Ergebnis weiter.
- Systeme im Pool IT übergeben untereinander mit WECHSEL, nicht mit NACHRICHT.
- Eine Nachricht zwischen Kunde und Organisation ohne System dazwischen läuft am Pool IT vorbei.
- Beginnt die neue Lane mit FRIST oder SENDEN, entfällt WECHSEL.
- FRIST steht nur für eine Wartezeit, die immer eintritt. Was bei Fristversäumnis geschieht, gehört nicht in den Happy Path.
- EINGABE und AUSGABE sind freiwillig, zusammen höchstens vier je AUFGABE. Es gelten die Regeln unter [Dokumente](#dokumente).
- Keine Verzweigungen, keine leeren Felder, jede Zeile ohne Umbruch.

## Aufgabentypen

| Typ | Wann |
|---|---|
| Benutzer | Nur bei Kunde und Organisation: Eine Person arbeitet am Computer, z. B. im Fachverfahren oder Onlineformular |
| Manuell | Nur bei Kunde und Organisation: Eine Person arbeitet ohne Computer, z. B. Akte ablegen, Ortstermin |
| Service | Ein System erledigt den Schritt von selbst, nur im Pool IT |
| Geschäftsregel | Ein System entscheidet oder rechnet nach festen Regeln, nur im Pool IT |
| Senden | Die Aufgabe besteht nur aus dem Versand. Danach folgt eine NACHRICHT |
| Empfangen | Die Aufgabe besteht nur aus dem Empfang. Sie steht direkt nach der NACHRICHT an dieselbe Lane, die dann ohne eigenes Ereignis bei ihr ankommt. Sie sendet selbst nichts und ist nicht der erste Schritt der Organisation |
| Skript | Nur im Pool IT: Ein Ablaufsystem führt ein Skript aus, in Fachprozessen selten |
| Einfach | Typ unklar oder nicht wichtig |

Lässt sich der Typ nicht aus den Angaben ableiten, nimm `Einfach` oder nenne den gewählten Typ als Annahme.

## Dokumente

Ein Dokument ist ein Datenobjekt: Eine Aufgabe erzeugt es, eine spätere verarbeitet es.

- **Gleicher Name, gleiches Dokument:** Schreibe es bei der erzeugenden Aufgabe als AUSGABE und bei jeder verarbeitenden als EINGABE, immer genau gleich. Das Werkzeug zeichnet es je Pool nur einmal und verbindet es mit beiden Aufgaben. Liegen sie weit auseinander, zeigt es dasselbe Dokument dort ein zweites Mal.
- **Status:** Ändert eine Aufgabe ein Dokument, bekommt es einen Status in eckigen Klammern, z. B. `EINGABE | Antrag` und `AUSGABE | Antrag [geprüft]`. Spätere Aufgaben verwenden den Namen mit Status.
- **Zwischen den Pools** wandert ein Dokument mit der NACHRICHT. Der andere Pool verwendet es danach als EINGABE unter demselben Namen.
- **Herkunft:** Jede EINGABE entsteht vorher als AUSGABE im selben Pool oder kommt mit einer NACHRICHT.
- **Weglassen:** Dokumente, die keine spätere Aufgabe verwendet und die nicht mit einer NACHRICHT weitergehen, entfallen. Ausnahme ist das Ergebnis des Prozesses.
- Register, Datenbanken und Fachverfahren sind keine Dokumente. Führen sie selbst einen Schritt aus, bekommen sie eine Lane im Pool IT, sonst nenne sie in der Beschreibung der Aufgabe.
- Nur Dokumente aufnehmen, die für das Verständnis wichtig sind. Namen höchstens 40 Zeichen.

## Beispiel

```
PROZESS | Bewohnerparkausweis online beantragen
KUNDE | Bewohner
IT | Online-Portal | Fachverfahren
ORGANISATION | Sachbearbeitung Verkehr
START | Bewohner | Parkausweis benötigt
AUFGABE | Bewohner | Antrag ausfüllen | Benutzer | Der Bewohner füllt den Antrag im Online-Portal aus und fügt Nachweise bei. Ergebnis ist der ausgefüllte Antrag.
AUSGABE | Antrag
AUFGABE | Bewohner | Antrag einreichen | Senden | Der Bewohner sendet den Antrag mit den Nachweisen ab. Ergebnis ist der eingereichte Antrag.
EINGABE | Antrag
NACHRICHT | Online-Portal | Onlineantrag eingegangen | Antrag mit Nachweisen
AUFGABE | Online-Portal | Pflichtangaben prüfen | Service | Das Portal prüft, ob alle Pflichtangaben vorhanden sind. Ergebnis ist der vorgeprüfte Antrag.
EINGABE | Antrag
AUSGABE | Antrag [vorgeprüft]
AUFGABE | Online-Portal | Antrag weiterleiten | Senden | Das Portal leitet den Antrag an die Sachbearbeitung weiter. Ergebnis ist der übergebene Antrag.
EINGABE | Antrag [vorgeprüft]
NACHRICHT | Sachbearbeitung Verkehr | Antrag eingegangen | Vorgeprüfter Antrag
AUFGABE | Sachbearbeitung Verkehr | Antrag prüfen | Benutzer | Die Sachbearbeitung prüft Hauptwohnsitz, Fahrzeug und Nachweise. Ergebnis ist der geprüfte Antrag.
EINGABE | Antrag [vorgeprüft]
AUSGABE | Antrag [geprüft]
AUFGABE | Sachbearbeitung Verkehr | Gebühr veranlassen | Benutzer | Die Sachbearbeitung gibt den geprüften Antrag im Fachverfahren frei. Ergebnis ist der Auftrag zur Gebührenfestsetzung.
EINGABE | Antrag [geprüft]
NACHRICHT | Fachverfahren | Antrag freigegeben | Freigegebener Antrag
AUFGABE | Fachverfahren | Gebühr berechnen | Geschäftsregel | Das Fachverfahren berechnet die Gebühr. Ergebnis ist die festgesetzte Gebühr.
AUFGABE | Fachverfahren | Gebührenbescheid erstellen | Service | Das Fachverfahren erstellt den Gebührenbescheid. Ergebnis ist der Gebührenbescheid.
AUSGABE | Gebührenbescheid
NACHRICHT | Sachbearbeitung Verkehr | Gebührenbescheid erhalten | Gebührenbescheid
ENDE | Fachverfahren | Gebühr festgesetzt
AUFGABE | Sachbearbeitung Verkehr | Parkausweis drucken | Benutzer | Die Sachbearbeitung druckt den Parkausweis. Ergebnis ist der gedruckte Parkausweis.
AUSGABE | Parkausweis
AUFGABE | Sachbearbeitung Verkehr | Parkausweis versenden | Senden | Die Sachbearbeitung versendet Parkausweis und Gebührenbescheid. Ergebnis ist der versandte Parkausweis.
EINGABE | Parkausweis
EINGABE | Gebührenbescheid
NACHRICHT | Bewohner | Parkausweis erhalten | Parkausweis und Gebührenbescheid
ENDE | Sachbearbeitung Verkehr | Parkausweis versandt
ENDE | Bewohner | Parkberechtigung erhalten
```
