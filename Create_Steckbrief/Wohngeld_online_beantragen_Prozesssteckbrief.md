# Prozesssteckbrief: Wohngeld online beantragen

> **Zweck dieses Templates:** Der Steckbrief ist die fachliche Grundlage für ein ADONIS-kompatibles BPMN-2.0-Modell in KOI-Struktur (Pools Kunde, Organisation, IT). Jeder Block nennt in der Zeile **BPMN-Ziel (ADONIS)**, zu welchen Modellelementen seine Angaben werden.

---

# Teil 1 – Kopfbereich

## Q Quellenverzeichnis [PFLICHT]
**BPMN-Ziel (ADONIS):** Keine Modellelemente. Nachweis, woher jede Angabe im Steckbrief stammt.

| ID | Typ | Titel / Beschreibung | Fundstelle | Stand | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Q01 | Chat | Prozessbeschreibung des Nutzers (Prozess "Wohngeld online beantragen", Einstiegs-URL) | Chatverlauf | 04.12.2026 | ausgewertet |
| Q02 | URL | Pressemeldung "Digitaler Wohngeldantrag vereinfacht Beantragung von Wohngeld" (Meldung vom 27.01.2023) | https://www.baden-wuerttemberg.de/de/service/alle-meldungen/meldung/pid/digitaler-wohngeldantrag-vereinfacht-beantragung-von-wohngeld | Abrufdatum 04.12.2026 | ausgewertet |
| Q03 | URL | Serviceportal Baden-Württemberg: Leistungsbeschreibung "Wohngeld beantragen" (Freigabevermerk 30.06.2026; auch über http://www.service-bw.de/wohngeld erreichbar, inhaltsgleich) | https://www.service-bw.de/zufi/leistungen/96 | Abrufdatum 04.12.2026 | ausgewertet |
| Q04 | URL | Ministerium für Landesentwicklung und Wohnen Baden-Württemberg: Wohngeld (Informationen, FAQ, Digitaler Wohngeldantrag) | https://mlw.baden-wuerttemberg.de/de/bauen-wohnen/wohnungsbau/wohngeld | Abrufdatum 04.12.2026 | ausgewertet |

## A Stammdaten [PFLICHT]
**BPMN-Ziel (ADONIS):** Modellattribute (Name, Version, Status, Verantwortliche).

| Feld | Wert | Quelle |
| :--- | :--- | :--- |
| **Prozessname** | Wohngeld online beantragen | Q01 |
| **Prozess-ID** | nn | – |
| **Prozesstyp** | Kernprozess [Annahme] | Q03 |
| **Prozessebene** | Teilprozess [Annahme] | Q03 |
| **Ist / Soll** | Ist-Prozess (öffentlich beschriebener Online-Prozess "Erstantrag auf Mietzuschuss"; interne Abläufe der Wohngeldbehörde [Annahme]) | Q02; Q03; Q04 |
| **Prozesseigner** | nn | – |
| **Prozessmanager** | nn | – |
| **Ersteller** | Steckbrief-Agent (KI-gestützt), fachlich zu prüfen | – |
| **Datum** | 04.12.2026 | – |
| **Version** | V01 | – |
| **Status** | Entwurf | – |
| **Geltungsbereich** | Wohngeldbehörden (Stadtverwaltung oder Landratsamt) in Baden-Württemberg, die den Onlineantrag auf Service-BW für ihr Zuständigkeitsgebiet aktiviert haben; Erstantrag auf Mietzuschuss | Q02; Q03; Q04 |

## B Zweck, Ziel und Abgrenzung [PFLICHT]
**BPMN-Ziel (ADONIS):** Modellbeschreibung. Der Scope legt fest, welches Element das Modell eröffnet und welches es beendet.

| Feld | Wert | Quelle |
| :--- | :--- | :--- |
| **Zweck** | Mieterhaushalte mit nicht ausreichendem Einkommen beantragen den Mietzuschuss (Wohngeld) bequem von zu Hause über ein dynamisches Onlineformular, das nur zutreffende Fragen anzeigt. Die Wohngeldbehörde entscheidet per Bescheid über den Anspruch. | Q02; Q03; Q04 |
| **Prozessziel (messbar)** | nn – kein Zielwert in den Quellen. Vorschlag: 90 % der vollständigen Onlineanträge sind innerhalb von 42 Kalendertagen beschieden [Annahme] | Q03 |
| **In Scope** | Vom Wohngeldbedarf (Mieterhaushalt) bis zum Erhalt des Bescheids (Bewilligung oder Ablehnung), einschließlich Nachforderung fehlender Unterlagen | Q03; Q04 |
| **Out of Scope** | Online-Antrag auf Lastenzuschuss (laut Q02 und Q04 erst in einer zweiten Phase); Antrag auf Weiterleistung; Auszahlung des Wohngelds; Widerspruchsverfahren; Änderungs- und Umzugsmitteilungen; Datenabgleich im Bewilligungszeitraum | Q02; Q03; Q04 |
| **Kunden / Leistungsempfänger** | Antragsteller (Mieterhaushalt, extern) | Q03; Q04 |
| **Detaillierungsgrad** | Fachsicht [Annahme] | Q01 |

## C Auslöser und Ergebnisse [PFLICHT]
**BPMN-Ziel (ADONIS):** Start- und Endereignisse je Pool. Inputs und Outputs werden zu Datenobjekten (Block I).

### C1 Startereignisse
| ID | Bezeichnung | Pool | Typ | Auslöser (wer oder was) | Häufigkeit | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| EV01 | Wohngeldbedarf entstanden | Kunde | blanko | Mieterhaushalt kann Wohnkosten mit eigenem Einkommen nicht ausreichend tragen | nn (landesweit rund 104.000 Haushalte im Wohngeldbezug, Stand 30.11.2025) | Q03; Q04 |
| EV10 | Onlineantrag eingegangen | IT | Nachricht | MF01 | – | Q02; Q03 |
| EV02 | Antrag eingegangen | Organisation | Nachricht | MF02 | – | Q03 [Annahme] |

### C2 Inputs
| Input | Datenobjekt-ID | Lieferant (intern/extern) | Kanal / Format | Quelle |
| :--- | :--- | :--- | :--- | :--- |
| Wohngeldantrag (Erstantrag Mietzuschuss) | D01 | Antragsteller (extern) | Onlineformular auf Service-BW | Q02; Q03 |
| Nachweise (Haushaltsmitglieder, Miete, Gesamteinkommen) | D04 | Antragsteller (extern) | nn | Q03 |

### C3 Prozessenden und Outputs
| ID | Bezeichnung | Pool | Art des Endes | Output (Datenobjekt-ID) | Empfänger | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| EV03 | Bescheid erhalten | Kunde | Erfolg | D02; D03 | Antragsteller | Q03 |
| EV11 | Antrag übermittelt | IT | Erfolg | D01 | Wohngeldbehörde (Pool Organisation) | Q03 [Annahme] |
| EV04 | Bewilligungsbescheid versendet | Organisation | Erfolg | D02 | Antragsteller | Q03; Q04 |
| EV05 | Ablehnungsbescheid versendet | Organisation | Ablehnung | D03 | Antragsteller | Q03 |

## D Beteiligte und Rollen [PFLICHT]
**BPMN-Ziel (ADONIS):** Pools (Kunde, Organisation, IT) und Lanes.

| Rolle | Pool | Lane | Intern / Extern | Blackbox | RACI | Aufgabe im Prozess | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Antragsteller (Mieterhaushalt) | Kunde | Antragsteller | extern | nein | I | Füllt Onlineantrag aus, reicht Nachweise nach, erhält Bescheid | Q02; Q03 |
| Sachbearbeitung Wohngeld | Organisation | Sachbearbeitung Wohngeld | intern | nein | R | Prüft Antrag und Unterlagen, fordert Nachweise nach, berechnet Anspruch, erstellt und versendet Bescheid | Q03; Q04 [Annahme] |
| Leitung Wohngeldbehörde | Organisation | Leitung Wohngeldbehörde | intern | nein | A | Trägt Gesamtverantwortung; in den Schritten nicht abgebildet | Q03 [Annahme] |
| Service-BW Onlineantrag | IT | Service-BW Onlineantrag | extern [Annahme] | nein | – | Nimmt Onlineantrag an und übermittelt die Antragsdaten an die Wohngeldbehörde | Q02; Q03 [Annahme] |

## K Schnittstellen zu anderen Prozessen [OPTIONAL]
**BPMN-Ziel (ADONIS):** Aufrufaktivität (Call Activity) für aufgerufene Prozesse; Verweis im Start- oder Endereignis für vor- und nachgelagerte Prozesse.

| Art | Prozess | Übergabe (was) | Bezug (ID) | Quelle |
| :--- | :--- | :--- | :--- | :--- |
| vorgelagert | Wohngeldanspruch vorab prüfen (Wohngeldrechner des Bundes, unverbindlich) | Orientierung zum Anspruch | EV01 | Q03; Q04 [Annahme] |
| nachgelagert | Wohngeld auszahlen | Bewilligungsbescheid (D02) | EV04 | Q03 |
| nachgelagert | Widerspruch bearbeiten | Bewilligungs- oder Ablehnungsbescheid (D02; D03) | EV05 | Q03 |

## L Kennzahlen und Risiken [OPTIONAL]
**BPMN-Ziel (ADONIS):** Keine Modellelemente. Grundlage für Analyse und Prozesscontrolling; bei Bedarf Textanmerkung am Bezugselement.

### L1 Kennzahlen (KPIs)
| ID | Kennzahl | Bezug | Zielwert | Messmethode | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| KPI01 | Durchlaufzeit Wohngeldbehörde | Gesamtprozess | < 42 Kalendertage [Annahme] | Zeitstempel EV04 bzw. EV05 – Zeitstempel EV02 | Q03 |
| KPI02 | Fallzahl Onlineanträge | Gesamtprozess | nn | Zähler EV02 je Monat | – |
| KPI03 | Fehlerquote (Anträge mit Nachforderung) | S06–S08 | < 30 % [Annahme] | Anzahl S07 / Anzahl EV02 je Monat | Q03 |
| KPI04 | Dauer der Nachreichung | S07–S08 | < 14 Kalendertage [Annahme] | Zeitstempel Ende S08 – Zeitstempel Ende S07 | Q03 |
| KPI05 | Quote Ablehnung wegen Fristablauf | S08–S13 | < 5 % [Annahme] | Anzahl EV06 / Anzahl EV02 je Monat | Q03 |

### L2 Schwachstellen, Risiken und Potenziale
| Art | Beschreibung | Bezug (ID) | Kontrolle / Maßnahme | Quelle |
| :--- | :--- | :--- | :--- | :--- |
| Schwachstelle | Hohes Antragsaufkommen führt zu längeren Bearbeitungszeiten | S06–S13 | KPI01 überwachen | Q03 |
| Medienbruch | Online nur für Erstantrag auf Mietzuschuss; Lastenzuschuss und Weiterleistung nur per Papierformular | S01 | Ausbau des Onlineangebots (zweite Phase) | Q02; Q03; Q04 |
| Verbesserungspotenzial | Übertragungsweg der Antragsdaten und Nachweise von Service-BW in die Wohngeldbehörde sowie eingesetztes Fachverfahren sind nicht bekannt (offene Klärung) | S14; S05; S08 | Klärung mit Wohngeldbehörde und IT-Dienstleister | Q02 |
| Risiko | Rechtswidrige Inanspruchnahme von Wohngeld | S09 | Datenabgleich der Haushaltsmitglieder durch die Wohngeldbehörde (IKS) | Q03 |
| Risiko | Unvollständige Anträge verzögern die Entscheidung | S06 | Dynamisches Formular blendet nur zutreffende Fragen ein; Nachforderung mit Frist (S07; EV06) | Q02; Q03 |

## M Modellierungsvorgaben und Verwaltung [OPTIONAL]
**BPMN-Ziel (ADONIS):** Modellattribute und Dokumentation des Modells.

### M1 Vorgaben
| Feld | Wert |
| :--- | :--- |
| **Notation / Tool** | BPMN 2.0, ADONIS (KOI-Struktur) |
| **Zweck des Modells** | Dokumentation [Annahme] |
| **Namenskonventionen** | Schritte: Objekt + Verb; Ereignisse: Objekt + Partizip; Gateways: Frage |
| **BPMN-Datei** | nn (noch nicht erstellt) |

### M2 Glossar
| Begriff | Definition | Quelle |
| :--- | :--- | :--- |
| Wohngeld | Von Bund und Land getragener Zuschuss zu den Wohnkosten bei nicht ausreichendem Einkommen | Q03; Q04 |
| Mietzuschuss | Wohngeld für Mieterinnen und Mieter | Q03 |
| Lastenzuschuss | Wohngeld für Eigentümerinnen und Eigentümer von selbst genutztem Wohnraum | Q03 |
| Wohngeldbehörde | Zuständige Stelle; je nach Wohnort die Stadtverwaltung oder das Landratsamt | Q03 |
| Service-BW | Landeseigene E-Government-Plattform Baden-Württemberg (Serviceportal) | Q02; Q03 |
| Komm.ONE | Kommunaler IT-Dienstleister, an der technischen Umsetzung des Onlineantrags beteiligt | Q02 |
| WoGG | Wohngeldgesetz | Q03 |
| WoGV | Wohngeldverordnung | Q03 |
| WoGVwV | Allgemeine Verwaltungsvorschrift zur Durchführung des Wohngeldgesetzes | Q03 |
| WoGGAG BW | Gesetz zur Ausführung des Wohngeldgesetzes (Baden-Württemberg) | Q03 |
| Erstantrag | Erstmalige Beantragung von Wohngeld (im Gegensatz zum Antrag auf Weiterleistung) | Q03 |
| Bewilligungszeitraum | Zeitraum der Wohngeldbewilligung, in der Regel 12 Monate | Q03; Q04 |
| IKS | Internes Kontrollsystem | – |

### M3 Änderungshistorie
| Version | Datum | Änderung | Ersteller (Rolle) |
| :--- | :--- | :--- | :--- |
| V01 | 04.12.2026 | Ersterstellung | Steckbrief-Agent (KI-gestützt) |

### M4 Freigabe
| Freigegeben durch (Rolle) | Datum | Vermerk |
| :--- | :--- | :--- |
| Prozesseigner | nn | Noch nicht freigegeben; Fachbereichs-Review ausstehend |

---

# Teil 2 – Ablauf

## E Prozessschritte [PFLICHT]
**BPMN-Ziel (ADONIS):** Tasks im jeweiligen Pool und in der jeweiligen Lane. Vorgänger und Nachfolger werden zu Sequenzflüssen. Unterprozesse werden zu Aufrufaktivitäten oder Teilprozessen.

### E1 Schrittübersicht
| ID | Bezeichnung | Pool | Lane | Aufgabentyp | Vorgänger | Nachfolger |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S01 | Onlineantrag ausfüllen | Kunde | Antragsteller | Benutzer | EV01 | S02 |
| S02 | Antrag einreichen | Kunde | Antragsteller | Senden | S01 | G01 |
| S03 | Nachforderung empfangen | Kunde | Antragsteller | Empfangen | G02 | S05 |
| S04 | Bescheid empfangen | Kunde | Antragsteller | Empfangen | G02 | EV03 |
| S05 | Nachweise nachreichen | Kunde | Antragsteller | Senden | S03 | G01 |
| S06 | Antrag prüfen | Organisation | Sachbearbeitung Wohngeld | Benutzer | G05 | G03 |
| S07 | Nachforderung versenden | Organisation | Sachbearbeitung Wohngeld | Senden | G03 | S08 |
| S08 | Nachweise empfangen | Organisation | Sachbearbeitung Wohngeld | Empfangen | S07 | G05 |
| S09 | Wohngeldanspruch berechnen | Organisation | Sachbearbeitung Wohngeld | Benutzer | G03 | G04 |
| S10 | Bewilligungsbescheid erstellen | Organisation | Sachbearbeitung Wohngeld | Benutzer | G04 | S11 |
| S11 | Bewilligungsbescheid versenden | Organisation | Sachbearbeitung Wohngeld | Senden | S10 | EV04 |
| S12 | Ablehnungsbescheid erstellen | Organisation | Sachbearbeitung Wohngeld | Benutzer | G06 | S13 |
| S13 | Ablehnungsbescheid versenden | Organisation | Sachbearbeitung Wohngeld | Senden | S12 | EV05 |
| S14 | Antragsdaten übermitteln | IT | Service-BW Onlineantrag | Senden | EV10 | EV11 |

### E2 Schrittdetails
| ID | Beschreibung | Input (D-ID) | Output (D-ID) | System (SYS-ID) | Bearbeitungszeit | Liegezeit | Unterprozess | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S01 | Antragsteller beantwortet im dynamischen Onlineformular (Erstantrag auf Mietzuschuss) nur die auf die Lebenssituation zutreffenden Fragen; Nachweise werden bereitgehalten | D04 | D01 (ausgefüllt) | SYS01 | nn | – | – | Q02; Q03 |
| S02 | Antragsteller reicht den ausgefüllten Onlineantrag bei der zuständigen Wohngeldbehörde ein | D01 | D01 (eingereicht) | SYS01 | nn | – | – | Q02; Q03 |
| S03 | Antragsteller erhält die Aufforderung der Wohngeldbehörde, fehlende Unterlagen innerhalb der mitgeteilten Frist nachzureichen | D05 | D05 | nn | nn | nn | – | Q03 |
| S04 | Antragsteller erhält die schriftliche Entscheidung (Bewilligung oder Ablehnung) | D02; D03 | D02; D03 | nn | – | nn | – | Q03 |
| S05 | Antragsteller reicht die geforderten Nachweise innerhalb der mitgeteilten Frist nach | D05 | D04 | nn | nn | – | – | Q03 |
| S06 | Sachbearbeitung prüft Antrag auf Vollständigkeit, Zuständigkeit und Nachweise (Haushaltsmitglieder, Miete, Gesamteinkommen) | D01; D04 | D01 (geprüft) | nn | nn | nn | – | Q03 [Annahme] |
| S07 | Sachbearbeitung fordert fehlende Unterlagen mit Fristsetzung beim Antragsteller nach | D01 (geprüft) | D05 | nn | nn | – | – | Q03 [Annahme] |
| S08 | Sachbearbeitung wartet auf die nachgereichten Nachweise | D04 | D04 | nn | – | nn | – | Q03 [Annahme] |
| S09 | Sachbearbeitung prüft die Anspruchsvoraussetzungen und berechnet das Wohngeld nach Haushaltsgröße, Gesamteinkommen und Miete; ein Datenabgleich der Haushaltsmitglieder ist zulässig | D01; D04 | D06 | SYS02 | nn | nn | – | Q03; Q04 [Annahme] |
| S10 | Sachbearbeitung erstellt den Bewilligungsbescheid (Bewilligung in der Regel für 12 Monate ab dem 1. des Antragsmonats) | D06 | D02 (erstellt) | SYS02 | nn | – | – | Q03; Q04 [Annahme] |
| S11 | Sachbearbeitung versendet den Bewilligungsbescheid an den Antragsteller | D02 | D02 (versendet) | nn | nn | – | – | Q03 |
| S12 | Sachbearbeitung erstellt den Ablehnungsbescheid (fehlender Anspruch oder Fristablauf bei Nachforderung) | D01 | D03 (erstellt) | SYS02 | nn | – | – | Q03 [Annahme] |
| S13 | Sachbearbeitung versendet den Ablehnungsbescheid an den Antragsteller | D03 | D03 (versendet) | nn | nn | – | – | Q03 |
| S14 | Service-BW übermittelt die Antragsdaten des Onlineantrags an die zuständige Wohngeldbehörde | D01 | D01 | SYS01 | nn | – | – | Q02; Q03 [Annahme] |

## F Ablauflogik und Entscheidungen [PFLICHT]
**BPMN-Ziel (ADONIS):** Gateways – nur XOR (exclusiveGateway), AND (parallelGateway), OR (inclusiveGateway), ereignisbasiert (eventBasedGateway). Bedingungen werden zu Beschriftungen der Sequenzflüsse.

| ID | Typ | Fragestellung | Nach Schritt | Ausgänge (Bedingung → Ziel-ID) | Standardpfad | Join-ID | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| G01 | XOR-Join | – | S02; S05 | – → G02 | – | – | Q03 [Annahme] |
| G02 | ereignisbasiert | Nachforderung oder Bescheid eingetroffen? | G01 | Nachforderung eingetroffen → S03; Bescheid eingetroffen → S04 | – | – | Q03 [Annahme] |
| G03 | XOR | Unterlagen vollständig (R05)? | S06 | ja → S09; nein → S07 | ja | – | Q03 |
| G04 | XOR | Wohngeldanspruch besteht (R01; R02; R03; R04)? | S09 | ja → S10; nein → G06 | ja | – | Q03; Q04 |
| G05 | XOR-Join | – | EV02; S08 | – → S06 | – | – | Q03 [Annahme] |
| G06 | XOR-Join | – | G04; EV06 | – → S12 | – | – | Q03 [Annahme] |

## G Zwischenereignisse und Ausnahmen [OPTIONAL]
**BPMN-Ziel (ADONIS):** Zwischenereignisse im Ablauf und Grenzereignisse (Boundary Events) an Schritten.

| ID | Art | Position | Bedingung / Frist | Reaktion → Ziel-ID | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| EV06 | Timer | angeheftet an S08 | Nachweise nicht innerhalb der mitgeteilten Frist eingegangen (Dauer nn) | Ablehnungsbescheid erstellen → G06 | Q03 [Annahme] |

## H Kommunikation (Nachrichtenflüsse) [PFLICHT]
**BPMN-Ziel (ADONIS):** Nachrichtenflüsse zwischen den Pools. Im KOI-Modell immer erforderlich.

| ID | Nachricht / Inhalt | Von | An | Kanal | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MF01 | Wohngeldantrag (D01) | Kunde: S02 | IT: EV10 | Online-Portal (Service-BW) | Q02; Q03 |
| MF02 | Antragsdaten (D01) | IT: S14 | Organisation: EV02 | nn | Q03 [Annahme] |
| MF03 | Nachforderung Unterlagen (D05) | Organisation: S07 | Kunde: S03 | nn | Q03 [Annahme] |
| MF04 | Nachweise (D04) | Kunde: S05 | Organisation: S08 | nn | Q03 [Annahme] |
| MF05 | Bewilligungsbescheid (D02) | Organisation: S11 | Kunde: S04 | schriftlich (Bescheid) | Q03 |
| MF06 | Ablehnungsbescheid (D03) | Organisation: S13 | Kunde: S04 | schriftlich (Bescheid) | Q03 |

## I Daten, Dokumente und Systeme [PFLICHT]
**BPMN-Ziel (ADONIS):** Datenobjekte und Datenspeicher. Systeme mit "Aktiver Teilnehmer = ja" werden Lanes im Pool IT (Block D); die Darstellung des Pools IT legt I3 fest.

### I1 Datenobjekte
| ID | Bezeichnung | Art | Statuswerte | Gespeichert in (SYS-ID) | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| D01 | Wohngeldantrag (Erstantrag Mietzuschuss) | Antrag | ausgefüllt; eingereicht; geprüft | SYS01; SYS02 | Q02; Q03 |
| D02 | Bewilligungsbescheid | Bescheid | erstellt; versendet | SYS02 | Q03 [Annahme] |
| D03 | Ablehnungsbescheid | Bescheid | erstellt; versendet | SYS02 | Q03 [Annahme] |
| D04 | Nachweise (Haushaltsmitglieder, Miete, Gesamteinkommen) | Nachweis | eingereicht | nn | Q03 |
| D05 | Nachforderung Unterlagen | Mitteilung | erstellt; versendet | nn | Q03 [Annahme] |
| D06 | Wohngeldberechnung | Daten | berechnet | SYS02 | Q03; Q04 [Annahme] |

### I2 IT-Systeme und Datenspeicher
| ID | System | Zweck im Prozess | Art | Schnittstelle | Aktiver Teilnehmer | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SYS01 | Service-BW Onlineantrag (Serviceportal Baden-Württemberg; technische Umsetzung unter Beteiligung von Komm.ONE) | Antrag elektronisch ausfüllen, einreichen und an die Wohngeldbehörde übermitteln | Portal | automatisiert [Annahme] | ja | Q02; Q03 |
| SYS02 | Fachverfahren Wohngeld der Wohngeldbehörde (Produkt nn) | Antragsdaten führen, Anspruch berechnen, Bescheide erstellen [Annahme] | Fachverfahren | nn | nein [Annahme] | Q03 |

### I3 Darstellung Pool IT [PFLICHT]
| SYS-ID | Eingang (MF-ID) | Verarbeitung im System (S-IDs) | Ausgang (MF-ID) | Verarbeitung bekannt | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SYS01 | MF01 | S14 | MF02 | ja [Annahme] | Q02; Q03 |

| Feld | Wert | Quelle |
| :--- | :--- | :--- |
| **Darstellung Pool IT** | Pool mit Lanes | Q02; Q03 |
| **Begründung** | Die Übermittlung der Antragsdaten durch Service-BW an die Wohngeldbehörde ist als Schritt erfasst; Details zu Schnittstelle und Plausibilitätsprüfungen sind offen (siehe L2) | Q02; Q03 |

## J Regeln und Vorgaben [OPTIONAL]
**BPMN-Ziel (ADONIS):** Geschäftsregel-Aufgaben (businessRuleTask), Bedingungen an Gateways, Textanmerkungen.

| ID | Regel / Vorgabe | Typ | Fundstelle | Bezug (ID) | Quelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R01 | Ob und in welcher Höhe Wohngeld besteht, hängt von Anzahl der Haushaltsmitglieder, Gesamteinkommen und Miete bzw. Belastung ab; bei Berechtigung besteht Rechtsanspruch | Gesetz | WoGG (Paragraf nn); Q04, Abschnitt "Wohngeld für Mieter und Eigentümer" | S09 | Q03; Q04 |
| R02 | Gesamteinkommen darf eine Grenze nicht überschreiten; Einkommensermittlung orientiert sich am Einkommensteuergesetz | Gesetz | WoGG (Paragraf nn); Q03, Abschnitt "Voraussetzungen" | G04 | Q03 |
| R03 | Kein Wohngeld bei Bezug bestimmter Transferleistungen (z.B. Grundsicherungsgeld, Hilfe zum Lebensunterhalt); Ausnahmen u.a. bei ausschließlichem Darlehen oder abgelehnter, entzogener oder versagter Leistung | Gesetz | WoGG (Paragraf nn); Q03, Abschnitt "Voraussetzungen" | G04 | Q03 |
| R04 | Wohnraumkosten müssen selbst getragen werden; Studierende mit BAföG-Anspruch dem Grunde nach haben keinen Wohngeldanspruch | Gesetz | WoGG (Paragraf nn); Q03, Abschnitte "Voraussetzungen" und Beschreibung | G04 | Q03 |
| R05 | Erforderliche Nachweise: Anzahl der Haushaltsmitglieder; Miete bzw. Belastung; Gesamteinkommen des Haushalts | Checkliste | Q03, Abschnitt "Erforderliche Unterlagen" | G03 | Q03 |
| R06 | Zuständig ist die Wohngeldbehörde (Stadtverwaltung oder Landratsamt); Gemeinden ohne Wohngeldzuständigkeit nehmen Anträge entgegen und leiten sie weiter | Geschäftsregel | Q03, Abschnitt "Zuständige Stelle" | S06 | Q03 |
| R07 | Bei formloser Antragstellung gilt der Antrag zum Zeitpunkt der formlosen Stellung; Unterlagen sind innerhalb der mitgeteilten Frist nachzureichen | Geschäftsregel | Q03, Abschnitt "Verfahrensablauf" | S07; EV06 | Q03 |
| R08 | Bewilligung in der Regel für 12 Monate ab dem 1. des Antragsmonats; Entscheidung schriftlich per Bescheid; Antrag kostenfrei | Geschäftsregel | Q03, Abschnitte "Verfahrensablauf" und "Kosten"; Q04, Abschnitt "Wohngeld beantragen" | S10; S11 | Q03; Q04 |
| R09 | Die Wohngeldbehörde darf die Haushaltsmitglieder regelmäßig durch Datenabgleich überprüfen | Gesetz | WoGG (Paragraf nn); Q03, Abschnitt "Hinweise" | S09 | Q03 |
| R10 | Rechtsgrundlagen: WoGG, WoGV, WoGVwV, WoGGAG BW | Gesetz | Q03, Abschnitt "Rechtsgrundlage" (Paragrafen nicht ausgewertet) | Gesamtprozess nn | Q03 |

---

# Teil 3 – Ausführbarkeit

## N Angaben für ausführbare Modelle [OPTIONAL]
**BPMN-Ziel:** Nur für ausführbare Modelle (z.B. Camunda). ADONIS-Modelle sind nicht ausführbar; bei Detaillierungsgrad "Management-Sicht" oder "Fachsicht" (Block B) "entfällt" eintragen.

entfällt

---

# Teil 4 – Qualitäts-Checkliste [PFLICHT]

**Vollständigkeit**
- [x] Mindestens ein Start- und ein Endereignis sind definiert, der Auslöser ist klar (C1, C3).
- [x] Alle Endzustände sind benannt, nicht nur der Erfolgsfall (C3). (Abbruch durch Antragsteller und Systemfehler nicht in den Quellen; nicht modelliert)
- [x] Jeder Schritt hat genau eine verantwortliche Rolle (E1, Spalte Lane).
- [x] Jeder Schritt hat einen Vorgänger und einen Nachfolger (E1).
- [x] Jede Entscheidung hat eine Fragestellung und alle Ausgänge mit Bedingung (F).
- [ ] Ausnahmen, Fristen und Eskalationen sind beschrieben (G). (nur Frist der Nachforderung beschrieben, Dauer nn; Bearbeitungsfristen und Eskalationen in den Quellen nicht genannt)
- [x] Jeder Wechsel zwischen Pools hat einen Nachrichtenfluss (H).
- [x] Für jedes aktive IT-System sind Eingang, Verarbeitung und Ausgang erfasst oder als "nn" gekennzeichnet; die Darstellung des Pools IT ist festgelegt und begründet, Blackbox nur bei fehlenden Informationen (I3, D).

**Eindeutigkeit**
- [x] Schrittbezeichnungen folgen dem Muster Objekt + Verb (E1).
- [x] Der Aufgabentyp ist für jeden Schritt angegeben (E1).
- [x] Fachbegriffe sind einheitlich und im Glossar erklärt (M2).

**Konsistenz und Abgrenzung**
- [x] Der Detaillierungsgrad ist einheitlich (B, E).
- [x] Der Scope ist abgegrenzt, Schnittstellen zu Vor- und Folgeprozessen sind benannt (B, K).
- [x] Daten und Dokumente sind eindeutig benannt, mit Input und Output pro Schritt (E2, I1).
- [x] Parallele Abläufe sind gekennzeichnet, jeder Split hat einen passenden Join (F). (keine parallelen Abläufe; Zusammenführungen über G01, G05, G06)
- [x] Jede referenzierte ID (EV, S, G, MF, D, SYS, R, KPI) ist in ihrem Block definiert.
- [x] Vorgänger und Nachfolger liegen immer im selben Pool (E1).

**Nachvollziehbarkeit**
- [x] Jede Tabellenzeile hat eine Quelle (Q-ID); "–" nur bei "nn" oder Verwaltungsangaben (Q).
- [x] Jede verwendete Q-ID ist in Block Q mit Status "ausgewertet" definiert (Q).
- [x] URLs haben ein Abrufdatum, Dokumente eine Fundstelle (Q).

**Datenschutz**
- [x] Es werden Rollen statt Personennamen verwendet, auch in Q und M (alle Blöcke).
- [x] Es sind keine personenbezogenen Daten einzelner Fälle enthalten (Kontakt-, Geburts-, Steuer-, Bank-, Gesundheitsdaten, Aktenzeichen).
- [x] Es sind keine Zugangsdaten oder internen technischen Details enthalten (Passwörter, Token, Servernamen, IP-Adressen).

**Validierung**
- [ ] Das Fachbereichs-Review durch Prozessbeteiligte ist erfolgt. (noch nicht durchgeführt)
- [ ] Die Kennzeichnung Ist oder Soll ist eindeutig (A). (Ist-Prozess auf Basis öffentlicher Quellen; interne Abläufe der Wohngeldbehörde sind Annahmen und durch Menschen zu bestätigen)
- [ ] Der Prozesseigner hat den Steckbrief freigegeben (M4). (Prozesseigner nn)
