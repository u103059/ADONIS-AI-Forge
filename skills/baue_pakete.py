#!/usr/bin/env python3
"""Baut alle Pakete der Skills mit ihrer Versionsnummer.

Aufruf:  python3 skills/baue_pakete.py ZIELORDNER

bpmn-adonis-ko-X-claude.zip       vollständiger Skill mit bpmn-js, z. B. für Claude Chat
bpmn-adonis-co-Y-agensi.zip       Skill für Agensi mit eigenem Namen und eigener Version, siehe agensi.py
bpmn-adonis-ko-X-typingmind.zip   Paket für TypingMind: Skill, beide Plugins, Anleitung
bpmn-adonis-koi-Z-claude.zip      vollständiger Skill mit den Pools Kunde, IT und Organisation, nur für Claude
moritz-M-claude.zip               Interview zur Prozessaufnahme, übergibt an die anderen Skills

TypingMind erhält einen eigenen kurzen Skill ohne Skripte und XML-Vorlagen aus
plugins/typingmind/skill, dort zeichnet immer das Plugin.
"""
import io
import re
import runpy
import sys
import zipfile
from pathlib import Path

import agensi

HIER = Path(__file__).resolve().parent
SKILL = HIER / "bpmn-adonis-ko"
SKILL_KOI = HIER / "bpmn-adonis-koi"
SKILL_MORITZ = HIER / "moritz"
PLUGINS = HIER.parent / "plugins" / "typingmind"


def lies(pfad):
    return pfad.read_bytes().replace(b"\r\n", b"\n")


def packe(dateien):
    puffer = io.BytesIO()
    with zipfile.ZipFile(puffer, "w", zipfile.ZIP_DEFLATED) as paket:
        for name, inhalt in dateien.items():
            paket.writestr(name, inhalt)
    return puffer.getvalue()


def skill(fuer_agensi=False, ordner=SKILL):
    dateien = {}
    for datei in sorted(ordner.rglob("*")):
        teile = datei.relative_to(ordner).parts
        if datei.is_file() and "__pycache__" not in teile and not (fuer_agensi and "bpmn-js" in teile):
            dateien["/".join((ordner.name, *teile))] = lies(datei)
    return packe(agensi.anpassen(dateien, version()) if fuer_agensi else dateien)


def skill_typingmind(v):
    name = SKILL.name
    liste = lies(SKILL / "references" / "schrittliste.md").decode("utf-8").replace("# Schrittliste", "## Schrittliste", 1)
    text = lies(PLUGINS / "skill" / "SKILL.md").decode("utf-8")
    text = text.replace("%%SCHRITTLISTE%%", liste.strip()).replace("%%VERSION%%", v)
    return packe({f"{name}/SKILL.md": text.encode("utf-8"), f"{name}/LICENSE": lies(SKILL / "LICENSE")})


def version(ordner=SKILL):
    """Versionsnummer aus SKILL.md, muss in allen Dateien gleich sein."""
    nummer = re.search(r'version: "(.+?)"', lies(ordner / "SKILL.md").decode("utf-8"))[1]
    for datei in ("SKILL.md", "assets/vorschau.html", "assets/ko_werkzeug.html", "scripts/erstelle_modell.py"):
        if not (ordner / datei).is_file() and ordner != SKILL:  # KOI hat kein Werkzeug für Chats ohne Codeausführung, Moritz besteht nur aus Text
            continue
        gefunden = set(re.findall(r'V(?:ersion|ERSION)(?: = ")? ?(\d+(?:\.\d+)+)', lies(ordner / datei).decode("utf-8")))
        if gefunden != {nummer}:
            sys.exit(f"{datei}: Version {gefunden or 'fehlt'} statt {nummer}")
    return nummer


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    ziel, v = Path(sys.argv[1]), version()
    runpy.run_path(str(PLUGINS / "baue_plugin.py"))
    ziel.mkdir(parents=True, exist_ok=True)
    anleitung = lies(PLUGINS / "ANLEITUNG.txt").decode("utf-8").replace("%%VERSION%%", v)
    pakete = {
        f"bpmn-adonis-ko-{v}-claude.zip": skill(),
        f"bpmn-adonis-koi-{version(SKILL_KOI)}-claude.zip": skill(ordner=SKILL_KOI),
        f"moritz-{version(SKILL_MORITZ)}-claude.zip": skill(ordner=SKILL_MORITZ),
        f"{agensi.NAME_AGENSI}-{agensi.VERSION}-agensi.zip": skill(fuer_agensi=True),
        f"bpmn-adonis-ko-{v}-typingmind.zip": packe({
            # Zeilenenden und BOM für den Windows-Editor
            "ANLEITUNG.txt": anleitung.replace("\n", "\r\n").encode("utf-8-sig"),
            f"1-Skill-bpmn-adonis-ko-{v}.zip": skill_typingmind(v),
            f"2-Plugin-bpmnio-view-{v}.json": lies(PLUGINS / "plugin-bpmnio-view.json"),
            f"2-Plugin-offline-view-{v}.json": lies(PLUGINS / "plugin-offline-view.json"),
            f"ko_werkzeug-{v}.html": lies(PLUGINS / "ko_werkzeug_bpmnio.html"),
        }),
    }
    for name, inhalt in pakete.items():
        (ziel / name).write_bytes(inhalt)
        print(f"{name}: {len(inhalt) // 1024} KB")


if __name__ == "__main__":
    main()
