# Modellierungsregeln für KO-Modelle

Inhalt: [Kopf und Namespaces](#kopf-und-namespaces) · [IDs](#ids) · [Prozess und Lanes](#prozess-und-lanes) · [Elemente](#elemente) · [Nachrichtenflüsse](#nachrichtenflüsse) · [Layout](#layout) · [Checkliste](#checkliste)

## Kopf und Namespaces

XML-Deklaration `<?xml version="1.0" encoding="utf-8"?>` und das `definitions`-Element unverändert aus der Vorlage übernehmen. Für ADONIS entscheidend:

- `targetNamespace="http://www.boc-group.com"` und `xmlns:adonis="http://www.boc-group.com"`
- Diagrammdaten mit den Präfixen `omgdc:Bounds` und `omgdi:waypoint`, nicht `dc:` oder `di:`

## IDs

Jede ID enthält eine neue UUID, Umlaute kommen darin nicht vor.

| Element | Format |
|---|---|
| Definition | `definition__[UUID]` |
| Collaboration | `Collaboration_[UUID]` |
| Process | `process_[UUID]` |
| LaneSet | `laneSet_[UUID]` |
| Verweis auf ein Dokument | `dataObjectReference_[UUID]`, das zugehörige `dataObject` hat `_` und dieselbe UUID |
| Ein- und Ausgabe in `ioSpecification` | `dataInput_[UUID]`, `dataOutput_[UUID]` mit der UUID der Verbindung |
| Participant, Lane, Aufgabe, Ereignis und alle Verbindungen | `_[UUID]` |

## Prozess und Lanes

- Genau zwei `participant`: "Kunde" und "Organisation", jeder mit eigenem `process`.
- Prozessattribute: `isExecutable="false"`, `isClosed="false"`, `processType="None"`.
- Jeder Pool hat mindestens eine Lane. Im Pool Organisation eine Lane je Rolle, benannt nach Funktion ("Sachbearbeitung"), nie nach Person.
- Jedes Element steht per `flowNodeRef` in genau einer Lane.
- Der Collaboration-Name ist der Prozessname.

## Elemente

- **Aktivitäten:** `task` (Einfach), `userTask` (Benutzer), `manualTask`, `serviceTask`, `businessRuleTask`, `scriptTask`, `sendTask` und `receiveTask`, alle mit `isForCompensation="false"`. Name aus Substantiv und Verb: "Antrag prüfen".
- **Start:** je Pool ein `startEvent`. Beim Kunden ohne Ereignisdefinition, in der Organisation mit `messageEventDefinition`, weil eine Nachricht des Kunden sie auslöst.
- **Ende:** je Pool ein `endEvent`, benannt im Perfekt.
- **Warten auf Antwort:** Empfängt ein Pool mitten im Ablauf eine Nachricht, dann mit `intermediateCatchEvent` und `messageEventDefinition`, z. B. "Meldebestätigung erhalten".
- **Nachricht senden:** Aufgabe (außer `receiveTask`) oder `intermediateThrowEvent` mit `messageEventDefinition`. `sendTask` und `receiveTask` haben immer einen Nachrichtenfluss.
- **Frist:** `intermediateCatchEvent` mit `timerEventDefinition`. Sie liegt im Ablauf, nicht am Rand einer Aufgabe.
- **Dokument:** `dataObjectReference` mit eigenem `dataObject`, beide mit Namen. Die Aufgabe erhält `ioSpecification` und eine `dataInputAssociation` (Dokument zur Aufgabe) oder `dataOutputAssociation` (Aufgabe zum Dokument). Der Aufbau folgt einem ADONIS-Export.
- **Dokumentfluss:** Ein Dokument steht je Pool möglichst nur einmal, mit `dataOutputAssociation` von der erzeugenden und `dataInputAssociation` zur verarbeitenden Aufgabe. Liegen sie weit auseinander, zeigt ein zweites `dataObjectReference` auf dasselbe `dataObject`. Der Status steht im Namen des Verweises, z. B. "Antrag [geprüft]".
- **Lane-Wechsel (Pflicht):** Geht der Ablauf im selben Pool in eine andere Lane über, steht dort zuerst ein `intermediateThrowEvent` ohne Ereignisdefinition. Es beschreibt den übergebenen Zustand mit Objekt und Partizip Perfekt: "Antrag geprüft". Es entfällt, wenn das erste Element der neuen Lane bereits ein Ereignis ist.
- **Sequenzflüsse:** nur innerhalb eines Pools. Jedes Element hat höchstens einen eingehenden und einen ausgehenden Fluss, und beide stehen auch als `incoming` und `outgoing` im Element.
- **Keine Gateways** und keine parallelen Zweige.

## Nachrichtenflüsse

- `messageFlow` in der Collaboration, immer zwischen den beiden Pools. Mindestens einer in jede Richtung, z. B. Antrag und Bescheid.
- `name` nennt den übermittelten Inhalt: "Meldebestätigung und Ausweisdokument".
- Quelle ist die sendende Aufgabe oder das sendende Ereignis, Ziel das empfangende Nachrichtenereignis oder ein `receiveTask`.
- Jeder Nachrichtenfluss erhält das `extensionElements` mit `adonis:connector` aus der Vorlage. Die Schreibweise `DISPLAY_DENOMNIATION` ist so in ADONIS-Exporten enthalten und darf nicht korrigiert werden.
- Weitere ADONIS-Erweiterungen sind nicht nötig, ADONIS ergänzt sie beim Import.

## Layout

Alle Angaben in Pixeln.

| Element | Breite × Höhe |
|---|---|
| Task | 151 × 76 |
| Ereignis | 36 × 36 |
| Dokument | 48 × 56, Name 100 breit, Mitte links bei Task-x + 12, rechts bei Task-x + 139 |
| Beschriftung eines Ereignisses | 100 × 40, unter dem Ereignis; darüber, wenn von unten eine Verbindung ankommt |

**Pools und Lanes**

- Kunde: x=10, y=0, Höhe 380. Organisation: x=10, y=390, also 10 Abstand. Mehrere Lanes beim Kunden verschieben die Organisation entsprechend.
- Lanes: x=40, Breite = Poolbreite − 30, lückenlos untereinander. Bei einer Lane Höhe 380, bei mehreren je 190, mit Dokumenten 260. Die unterste Lane des Kunden ist mit Dokumenten 380 hoch. Poolhöhe = Summe der Lanehöhen.
- Beide Pools gleich breit: mindestens 1830, sonst rechter Rand des letzten Elements + 90.
- Pools und Lanes mit `isHorizontal="true"`.

**Senkrechte Lage**, gerechnet ab der Oberkante der Lane. Alle Tasks einer Lane haben dieselbe y-Koordinate.

| Lanehöhe | Task | Ereignis | Mittellinie |
|---|---|---|---|
| 380 | +152 | +172 | +190 |
| 190 | +57 | +77 | +95 |
| 260 | +57 | +77 | +95 |
| 380, unterste Lane des Kunden mit Dokumenten | +57 | +77 | +95 |

Dokumente stehen in beiden Pools unter der Aufgabe, 24 Abstand, nie auf der Linie einer Nachricht. ADONIS setzt den Namen immer unter das Symbol, über der Aufgabe wäre die Verbindung deshalb verdeckt.

**Waagerechte Lage**

- Strikt von links nach rechts, 60 bis 80 Abstand zwischen Nachbarn. Erstes Startereignis bei x=120, erster Task bei x=220.
- Beide Pools teilen eine Zeitachse: Was später geschieht, steht weiter rechts. Der Kunde hat also eine Lücke, während die Organisation arbeitet.
- Übergaben stehen senkrecht untereinander. Für ein Ereignis mittig unter oder über einem Task gilt: Ereignis-x = Task-x + 58. Das betrifft Nachrichtenflüsse und Lane-Wechsel.

**Verbindungen (`BPMNEdge`)**

- In einer Lane: von der Mitte der rechten Kante (x + Breite) zur Mitte der linken Kante des nächsten Elements, auf der Mittellinie.
- Lane-Wechsel und Nachrichten: senkrecht von Unter- oder Oberkante zu Ober- oder Unterkante, bei x = Task-x + 76.
- Liegen Quelle und Ziel nicht übereinander: über vier Wegpunkte mit waagerechtem Stück im Zwischenraum der Pools, 5 Abstand zur Poolgrenze.
- Verbindungen dürfen keine fremden Elemente schneiden.

Jedes Element, jeder Pool, jede Lane und jeder Fluss braucht einen Eintrag im Diagrammteil.

## Checkliste

Das Prüfskript deckt die meisten dieser Punkte ab.

- [ ] Start und Ende leiten sich vom Kunden ab, alle Schritte sind lückenlos enthalten
- [ ] Zwei Pools, Kunde oben, je mit Start- und Endereignis
- [ ] Namespaces unverändert, alle IDs neu und im UUID-Format, keine Platzhalter übrig
- [ ] Keine Gateways, ein durchgehender Pfad je Pool
- [ ] Jeder Lane-Wechsel mit Zwischenereignis in der übernehmenden Lane
- [ ] Nachrichtenflüsse in beide Richtungen, benannt, mit `adonis:connector`
- [ ] Jeder Task mit passender Dokumentation
- [ ] Maße und y-Koordinaten eingehalten, Fluss von links nach rechts, nichts überlappt
- [ ] Jedes Element im Diagrammteil vorhanden
