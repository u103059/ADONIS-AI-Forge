# Skills für KI-Agenten

Skills nach dem offenen Format [Agent Skills](https://agentskills.io/specification), nutzbar mit Claude Code, Codex und Cursor.

| Skill | Zweck |
|---|---|
| [BPMN ADONIS KO](bpmn-adonis-ko/SKILL.md) (`bpmn-adonis-ko`) | Verwaltungsprozesse beschreiben und als BPMN-Modell mit den Pools Kunde und Organisation für ADONIS erstellen, als Standardablauf ohne Verzweigungen, mit Aufgabentypen, Nachrichtenereignissen, Fristen und Dokumenten. Entspricht dem Copilot-Agenten `ADONIS_BPMN_KO`. |
| [BPMN ADONIS KOI](bpmn-adonis-koi/SKILL.md) (`bpmn-adonis-koi`) | Wie BPMN ADONIS KO, zusätzlich mit dem Pool IT und einer Lane je System. Der Prozessname genügt, ein Prozesssteckbrief ist freiwillig. Braucht Codeausführung und ist für Claude gedacht. Entspricht dem Copilot-Agenten `ADONIS_BPMN_KOI`. |
| [Moritz](moritz/SKILL.md) (`moritz`) | Führt ein Interview zur Prozessaufnahme, ausgehend von einer groben Ablaufskizze, und schreibt ein Interviewprotokoll. Den Steckbrief erstellt danach `process-profile`, das Modell `bpmn-adonis-ko` oder `bpmn-adonis-ko-pro`, sofern installiert. Beruht auf dem Copilot-Agenten `Moritz`. |

## Installation

Den Ordner des Skills, z. B. `bpmn-adonis-ko`, in das Skill-Verzeichnis des Werkzeugs kopieren, danach eine neue Sitzung starten.

| Werkzeug | Für alle Projekte | Nur für ein Projekt | Aufruf |
|---|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | `/bpmn-adonis-ko` |
| Codex | `~/.agents/skills/` | `.agents/skills/` | `$bpmn-adonis-ko` |
| Cursor | `~/.agents/skills/` | `.agents/skills/` | `/bpmn-adonis-ko` |

Windows (PowerShell), im Hauptordner dieses Repositorys:

```powershell
# Claude Code
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force skills\bpmn-adonis-ko "$HOME\.claude\skills\"

# Codex und Cursor
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force skills\bpmn-adonis-ko "$HOME\.agents\skills\"
```

macOS und Linux:

```bash
mkdir -p ~/.claude/skills && cp -R skills/bpmn-adonis-ko ~/.claude/skills/   # Claude Code
mkdir -p ~/.agents/skills && cp -R skills/bpmn-adonis-ko ~/.agents/skills/   # Codex und Cursor
```

## Verwendung

Der Agent wählt den Skill selbst, wenn die Aufgabe passt, zum Beispiel:

> Modelliere den Prozess „Hund zur Hundesteuer anmelden" als KO-Modell für ADONIS.

Das Modell entsteht unter `Create_BPMN/ADONIS_KO_[Prozessname].bpmn`, daneben eine gleichnamige `.html`-Seite mit dem Diagramm. Das mitgelieferte Prüfskript braucht Python ab 3.8, aber keine Zusatzpakete.

## Claude Chat

In den Einstellungen „Codeausführung und Dateierstellung“ einschalten und den Ordner `bpmn-adonis-ko` als ZIP unter Customize > Skills hochladen. Der Skill stellt BPMN-Datei und Diagrammseite direkt im Chat bereit.

## Chats ohne Codeausführung, z. B. TypingMind

Ohne Codeausführung schreibt der Skill eine kurze Schrittliste. Daraus werden Diagramm und BPMN-Datei auf einem von zwei Wegen:

- **Seite:** [ko_werkzeug.html](bpmn-adonis-ko/assets/ko_werkzeug.html) im Browser öffnen, die Schrittliste einfügen und auf „Diagramm zeichnen“ klicken. Die Seite braucht kein Internet. Im Skill-Ordner zeichnet sie mit bpmn-js. Als einzelne Datei mit eingebautem bpmn-js gibt es sie als [ko_werkzeug_bpmnio.html](../plugins/typingmind/ko_werkzeug_bpmnio.html).
- **TypingMind-Plugin:** [plugin-bpmnio-view.json](../plugins/typingmind/plugin-bpmnio-view.json) über „Create new plugin“ und „Import plugin from JSON“ einbinden. Das Diagramm erscheint dann direkt im Chat. [plugin-offline-view.json](../plugins/typingmind/plugin-offline-view.json) ist dasselbe Plugin ohne bpmn-js, mit der Offline view (SVG). Nur eines der beiden Plugins einschalten.

## bpmn.io view und Offline view (SVG)

Kann der Agent Code ausführen, zeichnet [bpmn-js](https://github.com/bpmn-io/bpmn-js) 18.33.1 das Diagramm wie auf bpmn.io. Die Bibliothek liegt unter `bpmn-adonis-ko/assets/bpmn-js` und wird in jede Diagrammseite eingesetzt, die Seite lädt nichts aus dem Internet.

- bpmn-js hat eine [eigene Lizenz](bpmn-adonis-ko/assets/bpmn-js/LICENSE). Das bpmn.io-Logo in der Ecke des Diagramms darf nicht entfernt, verändert oder verdeckt werden.
- Fehlt der Ordner `assets/bpmn-js`, zeigt die Seite die eigene Zeichnung, die Offline view (SVG). Die BPMN-Datei ist in beiden Fällen gleich.

## Pakete und Version

`python3 skills/baue_pakete.py ZIELORDNER` baut alle Pakete mit der Versionsnummer aus `SKILL.md`:

- `bpmn-adonis-ko-X-claude.zip`: vollständiger Skill, z. B. für Claude Chat
- `bpmn-adonis-koi-Z-claude.zip`: der KOI-Skill mit eigener Versionsnummer
- `moritz-M-claude.zip`: der Interview-Skill mit eigener Versionsnummer
- `bpmn-adonis-co-Y-agensi.zip`: für Agensi unter dem Namen „BPMN Diagram for ADONIS (Customer/Organisation)“ mit eigener Versionsnummer, Unterschiede siehe `agensi.py`. Über den Agensi-MCP kommt der Skill nur als Text an, deshalb verlangt seine Anleitung, beide Skripte unverändert im selben Ordner zu speichern und die Prüfsummen zu vergleichen. Im Skript steckt dafür eine kleine Diagrammseite. Es lädt bpmn-js als npm-Paket für die „bpmn.io view“. Ohne Internet braucht es `assets/vorschau.html` und zeigt die „Offline view (SVG)“.
- `bpmn-adonis-ko-X-typingmind.zip`: für TypingMind, mit beiden Plugins, Anleitung und einem eigenen kurzen Skill aus `plugins/typingmind/skill`. Er enthält keine Skripte, weil die KI sie dort nur liest und sonst nachbaut.

Die Nummer steht auch in `vorschau.html`, `ko_werkzeug.html` und `erstelle_modell.py`. Das Skript bricht ab, wenn sie nicht überall gleich ist.
