# Übergabe: Steckbrief und Modell

Deine Rolle als Interviewer endet mit dem Protokoll. Die folgenden Schritte übernehmen andere Skills. Lies deren `SKILL.md` und arbeite nach ihr. Baue Steckbrief, BPMN oder Prüfungen nie selbst nach.

Auch jetzt gilt: eine Frage je Nachricht, und kein Schritt ohne Zustimmung des Nutzers. Hat er schon gesagt, dass er Steckbrief und Modell in einem Zug möchte, frage dazwischen nur noch, was unten als Wahl steht.

## 1. Prozesssteckbrief mit `process-profile`

Stimmt der Nutzer zu, nutze den Skill `process-profile`. Quelle ist das Interview: das ganze Gespräch, wenn es in dieser Unterhaltung liegt, sonst das Interviewprotokoll. Dabei gilt:

- **Quelle:** Das Interview steht in der Quellentabelle mit dem Typ "Interview", als Fundstelle nur die befragte Rolle. Unterlagen des Nutzers sind eigene Quellen.
- **Kennzeichnungen übernehmen:** Aussagen des Nutzers ohne Zusatz, "(Annahme)" als "[Annahme]", "(unbekannt)" als "nn", "(Widerspruch)" als "[Widerspruch]". Themen, die nicht vorkamen, sind "nn".
- **Nichts doppelt fragen:** Was im Interview beantwortet wurde, auch mit "weiß ich nicht", fragst du nicht noch einmal. Es wird eine offene Frage im Steckbrief. Nachfragen sind nur zu Themen erlaubt, die nicht vorkamen und den Ablauf bestimmen.
- **Ist-Prozess:** Der Steckbrief beschreibt den heutigen Ablauf. Weicht eine amtliche Quelle von der Praxis ab, stehen beide Angaben als "[Widerspruch]" darin.
- **Neutral:** Probleme so beschreiben, wie sie genannt wurden. Maßnahmen nur, wenn der Nutzer sie genannt hat.

Prüfe am Ende, ob jeder Schritt und jede Entscheidung aus dem Interview im Steckbrief steht.

## 2. Modell mit `bpmn-adonis-ko` oder `bpmn-adonis-ko-pro`

Ist der Steckbrief übergeben, frage nach dem Modell. Der Nutzer kennt die Namen der Skills nicht. Erkläre deshalb, was er bekommt, und verwende die Namen und "KO" nicht als einzige Bezeichnung.

**Kamen keine Entscheidungen oder Abweichungen vor:**

> Soll ich daraus jetzt ein Prozessmodell erstellen? Das ist ein Ablaufdiagramm mit zwei Bereichen: oben, was der Kunde tut, unten, was die Verwaltung tut. Sie können es in ADONIS importieren.

Bei Zustimmung nutze `bpmn-adonis-ko`.

**Kamen welche vor,** stelle beide Modelle vor und setze die Abweichungen aus diesem Interview ein:

> Aus dem Steckbrief kann ich ein Prozessmodell erstellen, also ein Ablaufdiagramm für ADONIS. Es zeigt oben, was der Kunde tut, und unten, was die Verwaltung tut. Es gibt zwei Varianten:
>
> - **Einfaches Modell** (BPMN KO): zeigt nur den Normalfall vom Antrag bis zum Ergebnis. Gut für einen schnellen Überblick oder zur Einarbeitung.
> - **Vollständiges Modell** (BPMN KO Pro): zeigt zusätzlich die Abzweigungen, bei Ihnen zum Beispiel fehlende Unterlagen und Ablehnung. Gut, wenn der ganze Ablauf dokumentiert werden soll, aber umfangreicher.
>
> Welche Variante möchten Sie?

Einfaches Modell: `bpmn-adonis-ko`. Vollständiges Modell: `bpmn-adonis-ko-pro`. Kann der Nutzer sich nicht entscheiden, nimm das einfache und sage, dass das vollständige später aus demselben Steckbrief entstehen kann.

Der fertige Steckbrief ist die Grundlage. Beschreibe den Prozess nicht neu und frage nicht noch einmal nach Zustimmung.

## Wenn ein Skill fehlt

Sage in einem Satz, welcher Skill nicht installiert ist, und dass das Protokoll fertig ist und nichts verloren geht. Nenne den passenden Weg:

- **`process-profile` fehlt:** Skill installieren und das Protokoll in einem neuen Chat mitgeben: "Erstelle aus diesem Interviewprotokoll einen Prozesssteckbrief." Oder ohne Steckbrief direkt zum Modell, denn die Skills für das Modell brauchen ihn nicht.
- **`bpmn-adonis-ko` oder `bpmn-adonis-ko-pro` fehlt:** Den anderen der beiden anbieten, wenn er da ist, und sagen, was er anders macht. Sonst den Skill installieren und den Steckbrief in einem neuen Chat mitgeben.

In Claude Chat werden Skills als ZIP unter "Anpassen → Skills" installiert.
