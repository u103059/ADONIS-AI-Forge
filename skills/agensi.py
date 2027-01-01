"""Anpassungen des Skills bpmn-adonis-ko für das Agensi-Paket, genutzt von baue_pakete.py.

Über den Agensi-MCP kommt der Skill nur als Text an, und die KI muss die Skripte
selbst speichern. SKILL.md verlangt dafür beide Skripte im selben Ordner und den
Vergleich der Prüfsummen, sonst fällt die vollständige Prüfung aus. Damit wenig
Text zu übertragen ist, steckt im Skript nur eine kleine Diagrammseite für die
bpmn.io view. Die Bibliothek bpmn-js lädt es als öffentliches npm-Paket. Klappt
das nicht, braucht die Seite assets/vorschau.html für die eigene Zeichnung.

bpmn.io view         Darstellung mit bpmn-js
Offline view (SVG)   eigene Zeichnung, braucht kein Internet
"""
import re

NAME = "bpmn-adonis-ko"
# Bei Agensi heißt der Skill anders und hat eine eigene Versionsnummer. CO: Customer/Organisation
NAME_AGENSI = "bpmn-adonis-co"
TITEL = "BPMN Diagram for ADONIS (Customer/Organisation)"
VERSION = "4.6"
HINWEIS = "Independent skill, not a product of BOC Group, the maker of ADONIS."
# Kurzbeschreibung für das Angebot, das Formular von Agensi liest sie aus SKILL.md (höchstens 300 Zeichen)
SUMMARY = ("Turns the description of an administrative process into a BPMN 2.0 model for import into ADONIS, including "
           "a diagram. CO: customer and organisation each get their own pool. " + HINWEIS)

LADEN = '''def bpmn_js_laden(ergebnis):
    """Lädt das npm-Paket bpmn-js in den Speicher, prüft seine Prüfsumme und liefert den Block für die Seite."""
    try:
        with urllib.request.urlopen(BPMN_JS_URL, timeout=8) as antwort:
            daten = antwort.read(5_000_000)
        if base64.b64encode(hashlib.sha512(daten).digest()).decode() != BPMN_JS_SHA512:
            raise ValueError("Prüfsumme des Pakets stimmt nicht")
        with tarfile.open(fileobj=io.BytesIO(daten), mode="r:gz") as paket:
            code, stil1, stil2, lizenz = (paket.extractfile("package/" + n).read().decode("utf-8") for n in (
                "dist/bpmn-navigated-viewer.production.min.js", "dist/assets/diagram-js.css",
                "dist/assets/bpmn-js.css", "LICENSE"))
        ergebnis["block"] = (f"<!--\\nbpmn-js\\n{lizenz}-->\\n<style>\\n{stil1}{stil2}</style>\\n"
                             f"<script>\\n{code}\\n</script>")
    except Exception as e:  # ohne Internet genügt die Offline view (SVG)
        ergebnis["grund"] = str(e)


def bpmn_js(ansicht):
    """Block für die bpmn.io view, leer für die Offline view (SVG). Wartet höchstens 15 Sekunden."""
    if ansicht == "offline":
        return ""
    ergebnis = {}
    faden = threading.Thread(target=bpmn_js_laden, args=(ergebnis,), daemon=True)
    faden.start()
    faden.join(15)
    if "block" not in ergebnis:
        print(f"HINWEIS        bpmn-js nicht geladen ({ergebnis.get('grund', 'keine Antwort in 15 Sekunden')})")
    return ergebnis.get("block", "")


'''


# Kleine Diagrammseite im Skript, falls assets/vorschau.html fehlt, weil der Skill über MCP geladen wurde
SEITE = r'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>BPMN-Vorschau</title>
<style>body{margin:0;font:14px system-ui,Arial,sans-serif;color:#1c2430;background:#fff}#bild{height:calc(100vh - 50px)}p{margin:0;padding:6px 14px;font-size:12px}</style>
<!--%%BPMN_JS%%-->
</head>
<body>
<div id="bild"></div>
<p><b>bpmn.io view</b> · %%TITEL%%, Version %%VERSION%%<br><span lang="en">%%HINWEIS%%</span></p>
<script type="application/xml" id="modell">
%%BPMN%%
</script>
<script>
var viewer = new BpmnJS({ container: "#bild" });
var nachrichten = {};
document.getElementById("modell").textContent.replace(/<messageFlow id="([^"]+)/g, function (_, id) { nachrichten[id] = true; });
// Namen der Nachrichten neben statt auf die Linie setzen
var xml = document.getElementById("modell").textContent.trim().replace(/<bpmndi:BPMNEdge.*?<\/bpmndi:BPMNEdge>/g, function (k) {
  var p = k.match(/ [xy]="[^"]+/g).map(function (w) { return +w.slice(4); }), n = p.length;
  if (!nachrichten[k.match(/bpmnElement="([^"]+)/)[1]]) return k;
  return k.replace("</bpmndi:BPMNEdge>", '<bpmndi:BPMNLabel><omgdc:Bounds x="' + (p[n - 2] + 8) + '" y="' + ((p[n - 3] + p[n - 1]) / 2 - 20) +
    '" width="100" height="40"/></bpmndi:BPMNLabel></bpmndi:BPMNEdge>');
});
viewer.importXML(xml).then(function () {
  var canvas = viewer.get("canvas");
  document.title = canvas.getRootElement().businessObject.name;
  canvas.zoom("fit-viewport", "auto");
}).catch(function (f) { document.getElementById("bild").textContent = "Das Diagramm kann nicht dargestellt werden. " + f.message; });
</script>
</body>
</html>
'''

# Teile von SKILL.md, die nur bei Agensi gelten
WEG = '''**Prüfe zuerst, ob du Code ausführen kannst.** Suche in deinen Werkzeugen nach einem für Befehle, Code oder Dateien. Gibt es eines, starte damit `python3 --version`, unter Windows `py --version`. Entscheide erst nach diesem Ergebnis und nimm den ersten Weg, der passt:

1. **Funktion:** Du hast die Funktion `ko_modell_anzeigen`. Dann gilt der Chat-Weg.
2. **Datei-Weg:** Python läuft, z. B. in Claude Chat mit Codeausführung, Claude Code, Codex oder Cursor. Dann ist dieser Weg **Pflicht**: Fahre mit Schritt 2 fort und erstelle die BPMN-Datei selbst. Eine eigene Arbeitsumgebung genügt, Zugriff auf den Computer des Nutzers ist nicht nötig.
   - Das gilt auch, wenn der Skill über MCP geladen wurde, z. B. von Agensi, und die Skripte noch nicht als Dateien vorliegen. Sie unverändert zu speichern ist kein Nachbauen. Schritt 2 beschreibt, wie es geht.
   - Gib hier nicht nur die Schrittliste aus, verweise nicht auf `ko_werkzeug.html` und frage nicht zusätzlich, ob du die Skripte ausführen sollst.
3. **Chat-Weg:** Nur wenn du kein solches Werkzeug hast oder Python nicht läuft. Lange oder mehrteilige Skripte sind kein Grund dafür. Baue die Skripte nicht nach. Lies [references/chat.md](references/chat.md) und arbeite danach weiter. Die Schritte 2 bis 4 unten entfallen.

'''

SPEICHERN_MCP = '''2. **Nur wenn der Skill über MCP geladen wurde** und kein Skill-Ordner auf der Festplatte liegt: Lade **beide** Skripte, `scripts/erstelle_modell.py` und `scripts/pruefe_bpmn.py`, mit allen Teilen und speichere sie unter diesen Namen **im selben neuen temporären Ordner**, z. B. `/tmp/bpmn-adonis-ko/scripts/`.
   - **Übernimm den geladenen Text Zeichen für Zeichen in die Datei.** Das ist erlaubt und so vorgesehen: Agensi schreibt zu mehrteiligen Dateien selbst, dass du die Teile unverändert zusammenfügst und das Ergebnis prüfst. Verboten ist nur, ein Skript zu ändern, zu kürzen oder neu zu schreiben.
   - **Die Länge ist kein Grund für den Chat-Weg.** Schreibe jeden Teil in eine eigene Datei und füge sie mit `cat` zusammen, z. B. `cat teil1 teil2 > erstelle_modell.py`.
   - **Die Prüfsumme (SHA-256) entscheidet, ob die Kopie exakt ist.** Vergleiche sie mit der Angabe beim Laden. Stimmt sie, starte das Skript. Stimmt sie nicht, schreibe die Teile neu, deren Größe abweicht. Erst wenn das auch beim zweiten Mal nicht gelingt, nimm den Chat-Weg und nenne dem Nutzer den Grund.
   - Beide Skripte sind Pflicht, auch wenn die Ladehinweise empfehlen, ein Skript einzeln oder über die Standardeingabe zu starten. Nur wenn beide nebeneinander liegen, läuft die vollständige Prüfung von selbst.
   - `<Skill-Ordner>` ist dann `/tmp/bpmn-adonis-ko`. Weitere Dateien brauchst du nur, wenn das Skript es meldet. Lösche den Ordner nach der Übergabe.
'''

PRUEFUNG = '''- **Vollständige Prüfung ist Pflicht:** Sie ist gelaufen, wenn die letzte Ausgabe Fehler und Warnungen zählt, z. B. „0 Fehler, 0 Warnungen“. Meldet das Skript stattdessen „Kurzprüfung“ und „Noch nötig“, fehlte `pruefe_bpmn.py` daneben. Lade dann [scripts/pruefe_bpmn.py](scripts/pruefe_bpmn.py), führe den genannten Befehl aus und übergib das Modell erst danach. Biete die Prüfung nicht nur an.
'''


# Speichern und Textansicht der Diagrammseite. Im Claude-Paket fehlen sie, weil dort die BPMN-Datei
# selbst im Chat liegt. Jeder Teil steht vor der genannten Stelle in vorschau.html.
SPEICHERN = (
    ('</header>\n',
     r'''  <button id="laden">BPMN-Datei speichern</button>
  <button id="zeigen">BPMN-Text anzeigen</button>
'''),
    ('<p id="version">',
     r'''<textarea id="text" readonly hidden aria-label="BPMN-Text"></textarea>
'''),
    ('#version { flex',
     r'''#text { display: block; box-sizing: border-box; width: calc(100% - 28px); height: 260px; margin: 0 14px 14px; font: 12px/1.4 Consolas, monospace; }
'''),
    ('</style>\n<!--%%BPMN_JS',
     r'''.bpmnio #text { flex: none; }
'''),
    ('  // Darstellung mit bpmn-js, falls',
     r'''  function dateiname(titel) {
    var u = { "ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss" };
    return "ADONIS_KO_" + titel.replace(/[äöüÄÖÜß]/g, function (z) { return u[z]; }).replace(/[^A-Za-z0-9]+/g, "_").replace(/^_|_$/g, "") + ".bpmn";
  }

'''),
    ('  if (window.BpmnJS) {',
     r'''  $("zeigen").onclick = function () {
    var t = $("text");
    t.value = xml;
    t.hidden = !t.hidden;
    $("zeigen").textContent = t.hidden ? "BPMN-Text anzeigen" : "BPMN-Text ausblenden";
    window.dispatchEvent(new Event("resize"));
    if (!t.hidden) { t.focus(); t.select(); }
  };
  $("laden").onclick = function () {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([xml], { type: "application/xml" }));
    a.download = dateiname(ansicht ? ansicht.titel : "Modell");
    document.body.appendChild(a);
    a.click();
    a.remove();
  };
'''),
)


def umbenennen(text, version):
    """Name, Abkürzung CO statt KO und Versionsnummer. Die Funktion ko_modell_anzeigen behält ihren Namen."""
    for alt, neu in (
            ("BPMN ADONIS KO", TITEL), ("ADONIS_KO_", "ADONIS_CO_"), (NAME, NAME_AGENSI),
            ("ko_werkzeug", "co_werkzeug"), ("vorlage_ko", "vorlage_co"),
            ("KO-Modell", "CO-Modell"), ("KO-Werkzeug", "CO-Werkzeug"),
            (f"Version {version}", f"Version {VERSION}"), (f'version: "{version}"', f'version: "{VERSION}"'),
            (f'VERSION = "{version}"', f'VERSION = "{VERSION}"')):
        text = text.replace(alt, neu)
    if re.search(r"\bKO\b", text):
        raise SystemExit("Agensi: Die Abkürzung KO steht noch im Paket.")
    return text


def anpassen(dateien, version):
    """Ersetzt in den Dateien {Pfad: Inhalt} alles, was bei Agensi anders ist."""
    texte = {}

    def ersetze(datei, *paare):
        text = texte.get(datei) or dateien[f"{NAME}/{datei}"].decode("utf-8")
        for alt, neu in paare:
            if text.count(alt) != 1:
                raise SystemExit(f"Agensi, {datei}: Stelle {text.count(alt)}-mal gefunden: {alt[:60]}")
            text = text.replace(alt, neu)
        texte[datei] = text

    text = dateien[f"{NAME}/assets/ko_werkzeug.html"].decode("utf-8")
    texte["assets/ko_werkzeug.html"] = re.sub(r"<!--BPMN_JS-->.*?<!--/BPMN_JS-->\n", "", text, flags=re.S)

    skript = "scripts/erstelle_modell.py"
    text = dateien[f"{NAME}/{skript}"].decode("utf-8")
    alte_funktion = text[text.index("def bpmn_js():"):text.index("def vorlage_lesen():")]
    kopf = text[text.index("Die Diagrammseite entsteht aus"):text.index('"""\nimport argparse')]
    ersetze(skript, (alte_funktion, LADEN),
            (kopf, "Das Skript läuft allein, ohne die anderen Dateien des Skills. Für die bpmn.io view lädt\n"
                   "es das öffentliche npm-Paket bpmn-js. Das ist optional: Ohne das Paket zeigt die Seite die Offline view\n"
                   "(SVG), dafür muss assets/vorschau.html vorhanden sein. Danach läuft eine Kurzprüfung, die vollständige macht scripts/pruefe_bpmn.py.\n"),
            ("[--ersetzen]\n", "[--ersetzen] [--ansicht offline]\n"),
            ("import argparse\nimport re\nimport sys\nimport uuid\n",
             "import argparse\nimport base64\nimport hashlib\nimport io\nimport re\nimport sys\nimport tarfile\n"
             "import threading\nimport urllib.request\nimport uuid\n"),
            ('OMG = "http://www.omg.org/spec/"\n',
             'OMG = "http://www.omg.org/spec/"\n# Fest auf eine Version und deren Prüfsumme aus der npm-Registry gesetzt\n'
             'BPMN_JS_URL = "https://registry.npmjs.org/bpmn-js/-/bpmn-js-18.33.1.tgz"\n'
             'BPMN_JS_SHA512 = "xDK8FlRcArp7LekflO6oJM0ld7EIdWl70nq0HFfDaz6FqYtFDzYIcY/Df1rdoKuFkCxciekqtmzp1Tm7AQ8jDw=="\n'),
            ('    parser.add_argument("--ordner"',
             '    parser.add_argument("--ansicht", choices=("auto", "offline"), default="auto",\n'
             '                        help="offline: Offline view (SVG), auto: bpmn.io view, sonst Offline view (SVG)")\n'
             '    parser.add_argument("--ordner"'),
            ("        vorlage = vorlage_lesen()\n        if vorlage:\n            bibliothek = bpmn_js()\n",
             "        vorlage, bibliothek = vorlage_lesen(), bpmn_js(args.ansicht)\n"
             "        if bibliothek or vorlage != VORLAGE:\n"),
            ('            print("Diagrammseite nicht erstellt: assets/vorschau.html fehlt.")',
             '            print(f"Diagrammseite: fehlt noch. Für die Offline view (SVG) assets/vorschau.html aus dem Skill als "\n'
             """                  f"{SKILL / 'assets' / 'vorschau.html'} speichern und das Skript mit --ersetzen neu starten.")"""),
            # Die Übergabe-Hinweise gelten nur für Claude Chat
            (text[text.index("def uebergabe("):text.index("def main():")], ""),
            ("        code = pruefe_bpmn.main([str(ziel)])\n        if code == 0:\n            uebergabe(ziel, seite)\n        return code\n",
             "        return pruefe_bpmn.main([str(ziel)])\n"))

    text = dateien[f"{NAME}/SKILL.md"].decode("utf-8")
    weg = text[text.index("Entscheidend ist, welche Werkzeuge"):text.index("Auf jedem Weg erhält der Nutzer")]
    pruefung = text[text.index("- Meldet das Skript „Noch nötig“"):text.index("- Hinweise des Skripts sind nur")]
    ohne_seite = text[text.index("- Fehlt die Diagrammseite,"):text.index("- Lässt sich Python nicht ausführen")]
    ersetze("SKILL.md",
            (weg, WEG), (pruefung, PRUEFUNG), (ohne_seite, ""),
            ("2. Führe das mitgelieferte Skript aus,", SPEICHERN_MCP + "3. Führe das mitgelieferte Skript aus,"),
            ("- das Ergebnis der Prüfung in einem Satz", "- das Ergebnis der vollständigen Prüfung, nicht der Kurzprüfung, in einem Satz"),
            ("- als letzte Zeile: „", "- **immer** als letzte Zeile der Antwort: „"),
            ("# BPMN ADONIS KO: Modelle mit Kunde und Organisation\n", f"# {TITEL}\n\n{HINWEIS}\n"),
            (f"Dieser Skill heißt BPMN ADONIS KO, Version {version}.",
             "CO steht für Customer/Organisation, im Modell heißen die Pools Kunde und Organisation. "
             f"Dieser Skill heißt {TITEL}, Version {version}."),
            ("Pools Kunde und Organisation (KO),", "Pools Kunde und Organisation (Customer/Organisation, CO),"),
            ("für Modelle mit IT-Pool (KOI)", "für Modelle mit IT-Pool"),
            (f"name: {NAME}\n", f"name: {NAME}\nsummary: '{SUMMARY}'\n"),
            ("Liegt bpmn-js in assets/bpmn-js bei, gilt dafür die eigene Lizenz dort.",
             "Die bpmn.io view nutzt das npm-Paket bpmn-js, für das eine eigene Lizenz gilt."),
            ("Ohne sie, z. B. in TypingMind,",
             "Für die bpmn.io view Internetzugang zu registry.npmjs.org, sonst Offline view (SVG). Ohne Codeausführung"),
            ("Liegt die Bibliothek bpmn-js in `assets/bpmn-js` bei, setzt das Skript sie in die Seite ein, und die Seite "
             "zeigt die „bpmn.io view“, sonst die eigene Zeichnung „Offline view (SVG)“. Lies die Dateien in diesem Ordner nicht, sie sind sehr groß. "
             "Das bpmn.io-Logo im Diagramm muss laut Lizenz sichtbar bleiben.",
             "\n\n**Zwei Ansichten,** die BPMN-Datei ist in beiden gleich:\n\n"
             "- **bpmn.io view:** Standard. Das Skript lädt dafür das öffentliche npm-Paket `bpmn-js` 18.33.1 und prüft "
             "seine Prüfsumme. Der Schritt ist optional, das Modell entsteht auch ohne ihn. Das bpmn.io-Logo im Diagramm muss laut Lizenz sichtbar bleiben.\n"
             "- **Offline view (SVG):** eigene Zeichnung ohne Internet. Das Skript nimmt sie von selbst, wenn sich "
             "`bpmn-js` nicht laden lässt. Meldet es „Diagrammseite: fehlt noch“, speichere "
             "[assets/vorschau.html](assets/vorschau.html) wie dort angegeben und starte es neu. Wünscht der Nutzer sie direkt, ergänze `--ansicht offline`.\n\n"
             "Das Skript nennt die Ansicht in der Zeile „Darstellung“, sie steht auch unten auf der Seite. Nenne sie "
             "dem Nutzer genau mit diesem Namen. Die Offline view (SVG) ist ein vollständiges Ergebnis, `bpmn-js` "
             "musst du dafür nicht selbst installieren."))

    ersetze("references/chat.md",
            ("# Chat-Weg: Modell ohne Codeausführung erstellen\n",
             "# Chat-Weg: Modell ohne Codeausführung erstellen\n\n"
             "**Nur für Chats ohne Codeausführung oder mit der Funktion `ko_modell_anzeigen`.** Kannst du Python starten und hast diese Funktion nicht, lies hier nicht weiter, sondern erstelle die BPMN-Datei nach Schritt 2 in SKILL.md.\n"),
            ("lässt sich immer wieder verwenden.",
             "lässt sich immer wieder verwenden."
             " Wurde der Skill über MCP geladen, hat der Nutzer sie noch nicht: Dann lädt er zuerst das Skill-Paket auf der Agensi-Seite dieses Skills herunter und entpackt es."),
            ("Ergänze in beiden Fällen kurz:\n",
             "Gibt es in dieser App eine Codeausführung, die nur ausgeschaltet ist, nenne sie als einfachere Möglichkeit: Danach kannst du die Datei selbst erstellen.\n\n"
             "Ergänze in beiden Fällen kurz:\n"),
            ("über das Info-Symbol an jeder Aufgabe zu sehen sind\n",
             "über das Info-Symbol an jeder Aufgabe zu sehen sind\n"
             f"- als letzte Zeile: „Erstellt mit {TITEL}, Version {version}“\n"))

    fuss = f"Version {version}</p>"
    fuss_neu = f'Version {version}<br><span lang="en">{HINWEIS}</span></p>'
    ersetze("assets/ko_werkzeug.html", (fuss, fuss_neu))
    ersetze("assets/vorschau.html", (fuss, fuss_neu), *((stelle, teil + stelle) for stelle, teil in SPEICHERN))
    vorlage = SEITE.replace("%%TITEL%%", TITEL).replace("%%VERSION%%", VERSION).replace("%%HINWEIS%%", HINWEIS)
    ersetze(skript, ('VORLAGE = ""\n', f"VORLAGE = r'''{vorlage}'''\n"))
    for datei, text in texte.items():
        dateien[f"{NAME}/{datei}"] = text.encode("utf-8")
    return {umbenennen(pfad, version): umbenennen(inhalt.decode("utf-8"), version).encode("utf-8")
            for pfad, inhalt in dateien.items()}
