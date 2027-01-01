#!/usr/bin/env python3
"""Erzeugt aus einer Schrittliste das BPMN-Modell und eine Seite mit dem Diagramm.

Aufruf:      python3 erstelle_modell.py SCHRITTLISTE.txt [--ordner ZIEL] [--ersetzen]
Ergebnis:    ZIEL/ADONIS_KOI_[Prozessname].bpmn und .html
Exit-Code:   0 = erstellt, 1 = Fehler in der Schrittliste oder beim Schreiben

Aufbau der Schrittliste: references/schrittliste.md. Die Diagrammseite entsteht aus
assets/vorschau.html. Liegt die Bibliothek bpmn-js in assets/bpmn-js, zeichnet sie das
Diagramm wie auf bpmn.io, sonst nutzt die Seite ihre einfache Darstellung.
"""
import argparse
import re
import sys
import uuid
from pathlib import Path
from xml.sax.saxutils import escape

sys.dont_write_bytecode = True
import pruefe_bpmn

SKILL = Path(__file__).resolve().parent.parent
BOC = "http://www.boc-group.com"
OMG = "http://www.omg.org/spec/"
CHAT = Path("/mnt/user-data/outputs")  # Ausgabeordner im Claude Chat
VERSION = "1.4"
ANHANG = ("EINGABE", "AUSGABE")
# Von oben nach unten
POOLS = {"KUNDE": "Kunde", "IT": "IT", "ORGANISATION": "Organisation"}
ARTEN = ("PROZESS", *POOLS, "START", "AUFGABE", *ANHANG, "NACHRICHT", "SENDEN", "FRIST", "WECHSEL", "ENDE")
TYPEN = {"einfach": "task", "benutzer": "userTask", "manuell": "manualTask", "service": "serviceTask",
         "senden": "sendTask", "empfangen": "receiveTask", "geschäftsregel": "businessRuleTask", "skript": "scriptTask"}


class Listenfehler(Exception):
    pass


class Objekt:
    def __init__(self, **werte):
        self.id = str(uuid.uuid4())
        self.__dict__.update(werte)


def umbruch(text, breite):
    """Schätzt die Zahl der Zeilen bei höchstens breite Zeichen je Zeile."""
    zeilen, platz = 1, breite
    for wort in text.split():
        if len(wort) > platz and platz < breite:
            zeilen, platz = zeilen + 1, breite
        zeilen, platz = zeilen + (len(wort) - 1) // breite, platz - len(wort) % breite - 1
    return zeilen


def attr(text):
    return escape(text, {'"': "&quot;"})


def zerlegen(text):
    """Liefert je Listenzeile Nummer, Text, Art und Felder. Aufzählungszeichen, Tabellenstriche und Text
    ohne Felder stören nicht, umbrochene Beschreibungen werden wieder zusammengesetzt."""
    zeilen = []
    for nr, roh in enumerate(text.splitlines(), 1):
        t = re.sub(r"\s*\|$", "", re.sub(r"^(?:\||[-*]\s|\d+[.)]\s)\s*", "", roh.strip()))
        if not t or t.startswith("```"):
            continue
        f = [s.strip() for s in t.split("|")]
        art, letzte = re.sub(r"[*`]", "", f[0]).upper(), zeilen[-1] if zeilen else None
        if art in ARTEN:
            zeilen.append(Objekt(nr=nr, roh=t, art=art, f=(f[1:3] + ["", ""])[:2] + f[3:]))
        elif len(f) > 1:
            raise Listenfehler(f'Schrittliste, Zeile {nr}: "{f[0]}" ist unbekannt. Erlaubt sind {", ".join(ARTEN)}')
        elif letzte and letzte.art == "AUFGABE" and len(letzte.f) > 2:
            letzte.f[-1] += " " + t
    return zeilen


def lesen(text):
    pools, knoten, nachrichten, hinweise, zeilen = [], [], [], [], zerlegen(text)
    titel, rechts, z = "", 54, None

    def fehler(meldung):
        raise Listenfehler("Schrittliste, " + (f"Zeile {z.nr}: {meldung}\n  {z.roh}" if z else f"Ende: {meldung}"))

    def gleich(name):
        return re.sub(r"\s", "", name.lower())

    def lane_von(pool, name):
        return next((l for l in pool.lanes if gleich(l.name) == gleich(name)), None)

    def pool_von(name):
        return next((p for p in pools if lane_von(p, name)), None)

    def pool_zu(name):
        pool = pool_von(name)
        if not pool:
            fehler((f'Lane "{name}" ist nicht angelegt' if name else "Lane fehlt")
                   + ". Vorhanden: " + ", ".join(l.name for p in pools for l in p.lanes))
        return pool

    def neu(typ, lane, name, doku="", unter=None, spalte=False, plan=None):
        """unter: Element, von dem die Linie senkrecht ankommt; spalte: eigene Spalte statt genau darunter"""
        nonlocal rechts
        pool = pool_zu(lane)
        vor = pool.letzter
        if not name:
            fehler("Name fehlt")
        aufgabe = typ in TYPEN.values()
        if aufgabe and not doku:
            fehler("Beschreibung der Aufgabe fehlt")
        if vor and vor.typ == "endEvent":
            fehler(f"Im Pool {pool.name} steht schon ein ENDE, danach darf dort nichts mehr kommen")
        if not vor and typ != "startEvent":
            fehler(f"Der Pool {pool.name} hat noch keinen Start. " + (
                "Es fehlt eine Zeile START" if pool.name == "Kunde" else "Er beginnt mit einer NACHRICHT aus einem anderen Pool"))
        b, h, halb = (151, 76, 76) if aufgabe else (36, 36, 18)
        if aufgabe and unter and not spalte and not unter.aufgabe:  # Platz für die Aufgabe unter einem Ereignis
            unter.x, unter.mx, rechts = unter.x + 58, unter.mx + 58, rechts + 58
        x = unter.mx - halb if unter and not spalte else rechts + 66
        k = Objekt(typ=typ, name=name, doku=doku, pool=pool, lane=lane_von(pool, lane), vor=vor, nach=None, unter=unter,
                   b=b, h=h, x=x, mx=x + halb, fluss=str(uuid.uuid4()), nachricht=False, frist=False, aufgabe=aufgabe, sendet=False, zeile=z,
                   dokumente=[], ein=[], aus=[])
        rechts = max(rechts, x + (93 if spalte and not aufgabe else b))
        # Dokumente stehen unter der Aufgabe: links der Mitte, wenn dort Platz ist, sonst rechts davon.
        # Von dem Dokument ganz rechts führt eine Linie unter den folgenden Elementen durch zur nächsten Aufgabe.
        frei, links = x + 94, plan and not plan.von_unten
        for d in sorted(plan.dokumente, key=lambda d: ("", "oben", "unten").index(d.kanal)) if plan else ():
            if links and d.kanal != "unten":
                d.mx, links = x + 12, False
            else:
                d.mx, frei = frei + 45, frei + 110
            rechts = max(rechts, frei - 10)
        if plan:
            plan.k, k.dokumente = k, plan.dokumente
        if vor:
            vor.nach = k
        pool.letzter = k
        knoten.append(k)
        return k

    def wechsel(lane, name, typ="intermediateThrowEvent"):
        pool = pool_zu(lane)
        vor = pool.letzter
        darunter = vor and vor is knoten[-1] and vor.aufgabe and vor.lane is not lane_von(pool, lane)
        return neu(typ, lane, name, unter=vor if darunter else None)

    def aufgabe(lane, typ, unter=None, spalte=False):
        """Legt die Aufgabe aus der Zeile z an."""
        if typ == "receiveTask" and not unter:
            typ = "task"
            hinweise.append(f'Zeile {z.nr}: "{z.f[1]}" ist jetzt vom Typ Einfach. Empfangen geht nur direkt nach einer NACHRICHT '
                            "an dieselbe Lane, wenn der Pool dort schon arbeitet.")
        return neu(typ, lane, z.f[1], " | ".join(z.f[2:]), unter, spalte, z.plan)

    for z in zeilen:
        if z.art == "PROZESS":
            titel = z.f[0]
        elif z.art in POOLS:
            namen = [n for n in z.f if n]
            if not namen:
                fehler("Lane fehlt")
            pool = next((p for p in pools if p.name == POOLS[z.art]), None)
            if not pool:
                pool = Objekt(name=POOLS[z.art], letzter=None, lanes=[])
                pools.append(pool)
            for n in namen:
                if pool_von(n):
                    fehler(f'Lane "{n}" ist doppelt')
                pool.lanes.append(Objekt(name=n))
    z = None
    if not titel:
        fehler("Die Zeile PROZESS mit dem Namen fehlt")
    fehlt = [art for art, name in POOLS.items() if name not in [p.name for p in pools]]
    if fehlt:
        fehler("Es fehlt eine Zeile " + " und ".join(fehlt))
    pools.sort(key=lambda p: list(POOLS.values()).index(p.name))

    # Aufgabentyp abtrennen, EINGABE und AUSGABE der Aufgabe darüber zuordnen
    letzte, ablauf = None, []
    for z in zeilen:
        if z.art == "AUFGABE":
            letzte, z.anhang, z.typ, typ = z, [], "task", ""
            if len(z.f) > 2:
                typ = re.sub(r"[-\s]*(aufgabe|task)$|[*`]", "", z.f[2].lower())
            if typ in TYPEN:
                z.typ = TYPEN[typ]
                del z.f[2]
            elif len(z.f) > 3 and " " not in z.f[2]:
                fehler(f'Aufgabentyp "{z.f[2]}" ist unbekannt. Erlaubt sind ' + ", ".join(t.capitalize() for t in TYPEN))
            in_it = pool_zu(z.f[0]).name == "IT"
            if in_it and z.typ in ("userTask", "manualTask"):
                hinweise.append(f'Zeile {z.nr}: "{z.f[1]}" erledigt ein Mensch und gehört zu Kunde oder Organisation, nicht in den Pool IT.')
            elif not in_it and z.typ in ("serviceTask", "businessRuleTask", "scriptTask"):
                hinweise.append(f'Zeile {z.nr}: "{z.f[1]}" erledigt ein System und gehört in den Pool IT.')
        elif z.art in ANHANG:
            f = [t for t in z.f if t]
            if len(f) > 1 and pool_von(f[0]):
                f = f[1:]
            if not letzte or not f:
                fehler(f"{z.art} " + ("braucht einen Namen" if letzte else "steht vor der ersten AUFGABE, gehört aber direkt hinter eine"))
            if len(letzte.anhang) > 3:
                fehler("Zu einer AUFGABE passen höchstens vier Zeilen EINGABE und AUSGABE")
            if "speicher" in " ".join(f[1:]).lower():
                hinweise.append(f'Zeile {z.nr}: "{f[0]}" weggelassen. Datenspeicher kann dieser Skill nicht darstellen.')
                continue
            if len(f[0]) > 40:
                fehler("Der Name ist zu lang, höchstens 40 Zeichen")
            letzte.anhang.append((z.art, f[0], z.nr))
            continue
        ablauf.append(z)

    # Eine NACHRICHT geht von der letzten AUFGABE oder SENDEN-Zeile eines anderen Pools aus. Steht dazwischen schon
    # dessen WECHSEL oder ENDE, rückt diese Zeile hinter die Nachricht.
    folge = []
    for z in ablauf:
        if z.art in ("PROZESS", *POOLS):
            continue
        spaeter = []
        if z.art == "NACHRICHT":
            ziel = pool_zu(z.f[0])
            z.von = next((f for f in reversed(folge) if f.art in ("AUFGABE", "SENDEN") and pool_zu(f.f[0]) is not ziel), None)
            if not z.von:
                fehler("Vor der NACHRICHT fehlt in einem anderen Pool eine AUFGABE oder Zeile SENDEN, von der sie ausgeht")
            for i in range(len(folge) - 1, folge.index(z.von), -1):
                if folge[i].art in ("WECHSEL", "ENDE") and pool_von(folge[i].f[0]) is pool_von(z.von.f[0]):
                    spaeter.insert(0, folge.pop(i))
        folge += [z, *spaeter]
    # Folgt im empfangenden Pool eine AUFGABE vom Typ Empfangen, kommt die Nachricht direkt dort an
    for i, z in enumerate(folge):
        z.empfang = None
        if z.art == "NACHRICHT":
            danach = next((f for f in folge[i + 1:] if pool_von(f.f[0]) is pool_von(z.f[0])), None)
            if danach and danach.art == "AUFGABE" and danach.typ == "receiveTask":
                z.empfang = danach
                folge.remove(danach)

    # Dokumente planen: Jedes steht je Pool möglichst nur einmal, bei der Aufgabe, die es erzeugt. Zur nächsten Aufgabe
    # führt eine Linie, wenn sie nah genug ist. Sonst steht dort ein zweiter Verweis auf dasselbe Dokument.
    aufgaben = [(i, a) for i, z in enumerate(folge) for a in (z.empfang if z.art == "NACHRICHT" else z,) if a and a.art == "AUFGABE"]
    for i, z in aufgaben:
        z.plan = Objekt(pool=pool_zu(z.f[0]), lane=lane_von(pool_zu(z.f[0]), z.f[0]), stelle=i, dokumente=[], von_unten=False,
                        eingaenge=set(), k=None)
    gezeigt, objekte = {}, {}

    def zeige(z, name):
        """Neues Symbol bei der Aufgabe z."""
        kern = (z.plan.pool.name, gleich(name.split(" [")[0]))
        d = Objekt(name=name, bei=z.plan, kanal="", ziele=[], quelle=None, genutzt=False, objekt=None, neu=kern not in objekte)
        d.objekt = objekte.setdefault(kern, d.id)
        z.plan.dokumente.append(d)
        gezeigt[z.plan.pool.name, gleich(name)] = d
        return d

    def kanal(d, plan):
        """Weg der Linie vom Symbol zur Aufgabe: unten auf Höhe des Symbols, oben zwischen Aufgabe und Symbol."""
        a = d.bei
        dazwischen = [f for f in folge[a.stelle + 1:plan.stelle] if pool_von(f.f[0]) is a.pool]
        in_lane = [f for f in dazwischen if lane_von(a.pool, f.f[0]) is a.lane]
        if plan.stelle - a.stelle > 5 or sum(f.art == "AUFGABE" for f in dazwischen) > 1 \
                or any(p.plan.dokumente for i, p in aufgaben if a.stelle < i < plan.stelle and p.plan.lane is a.lane):
            return ""
        belegt = {b.kanal for b in a.dokumente if b is not d}
        for weg in (d.kanal,) if d.kanal else ("unten", "oben"):
            if weg not in belegt | plan.eingaenge and (weg == "unten" or not in_lane):
                return weg
        return ""

    for i, z in aufgaben:
        for art, name, nr in sorted(z.anhang, key=lambda a: a[0] == "AUSGABE"):
            d = gezeigt.get((z.plan.pool.name, gleich(name)))
            if art == "EINGABE":
                if d:
                    d.genutzt = True
                    if any(ziel is z.plan for ziel, _ in d.ziele):
                        continue
                    weg = kanal(d, z.plan) if d.bei is not z.plan else ""
                    if weg:
                        d.kanal = weg
                        z.plan.eingaenge.add(weg)
                        z.plan.von_unten |= z.plan.pool.lanes.index(z.plan.lane) <= d.bei.pool.lanes.index(d.bei.lane)
                        d.ziele.append((z.plan, str(uuid.uuid4())))
                        continue
                elif not any(f.art == "NACHRICHT" and pool_von(f.f[0]) is z.plan.pool for f in folge[:i + 1]):
                    hinweise.append(f'Zeile {nr}: "{name}" entsteht in keiner Aufgabe davor und kommt mit keiner NACHRICHT. '
                                    "Ergänze die AUSGABE, die es erzeugt, oder lass es weg.")
                if not d or d.bei is not z.plan:
                    d = zeige(z, name)
                    d.genutzt = True
                    d.ziele.append((z.plan, str(uuid.uuid4())))
            elif d and (d.bei is z.plan or any(ziel is z.plan for ziel, _ in d.ziele)):
                hinweise.append(f'Zeile {nr}: "{name}" ist hier Eingabe und Ausgabe zugleich. Gib der AUSGABE einen Status, z. B. "{name} [geprüft]".')
            else:
                d = zeige(z, name)
                d.quelle, d.nr = str(uuid.uuid4()), nr
                d.genutzt = any(f.art == "NACHRICHT" and pool_von(f.f[0]) is not z.plan.pool
                                and (f is folge[i + 1] or gleich(name.split(" [")[0]) in gleich(" ".join(f.f[2:]))) for f in folge[i + 1:])
    for _, z in aufgaben:
        for d in z.plan.dokumente:
            if d.quelle and not d.genutzt:
                hinweise.append(f'Zeile {d.nr}: "{d.name}" verwendet keine spätere Aufgabe. Lass es weg, außer es ist das Ergebnis des Prozesses.')

    for z in folge:
        a, b, c = z.f[0], z.f[1], " | ".join(z.f[2:])
        pool = pool_zu(a)
        vor = pool.letzter
        if z.art == "START":
            if vor:
                hinweise.append(f"Zeile {z.nr}: START weggelassen, der Pool {pool.name} hat schon einen Start.")
            else:
                neu("startEvent", a, b)
        elif z.art == "AUFGABE":
            if vor and vor.typ != "endEvent" and vor.lane is not lane_von(pool, a):
                name = "Übergabe an " + lane_von(pool, a).name
                wechsel(a, name)
                hinweise.append(f'Zeile {z.nr}: Vor "{b}" fehlte eine Zeile WECHSEL. Das Ereignis heißt jetzt "{name}", '
                                'besser ist ein Zustand wie "Antrag geprüft".')
            aufgabe(a, z.typ)
        elif z.art == "ENDE":
            neu("endEvent", a, b)
        elif z.art == "FRIST":
            wechsel(a, b, "intermediateCatchEvent").frist = True
        elif z.art == "SENDEN":
            neu("intermediateThrowEvent", a, b).sendet = True
        elif z.art == "WECHSEL":
            wechsel(a, b)
        else:  # NACHRICHT
            if not c:
                fehler("NACHRICHT braucht drei Felder: Lane des Empfängers, Ereignis und Inhalt")
            sender = pool_zu(z.von.f[0])
            von = sender.letzter
            if not von or not (von.aufgabe or von.sendet) or von.typ == "receiveTask":
                fehler(f"Vor der NACHRICHT fehlt im Pool {sender.name} eine AUFGABE oder Zeile SENDEN, von der sie ausgeht"
                       + (". Eine AUFGABE vom Typ Empfangen kann nichts senden" if von and von.typ == "receiveTask" else ""))
            andere = [n for n in nachrichten if n.von is von]
            nummer = 0 if von is knoten[-1] else andere[-1].nummer + 1 if andere else 1
            if nummer > 3:
                fehler("Eine AUFGABE sendet zu viele Nachrichten, höchstens drei sind möglich")
            if von.sendet and andere:
                fehler("Nach SENDEN ist nur eine NACHRICHT möglich")
            direkt = z.empfang and vor and vor.typ != "endEvent" and vor.lane is lane_von(pool, a) \
                and lane_von(pool, a) is lane_von(pool, z.empfang.f[0])
            if direkt:
                z = z.empfang
                k = aufgabe(a, "receiveTask", von, nummer > 0)
            else:
                k = neu("intermediateCatchEvent" if vor else "startEvent", a, b or c, unter=von, spalte=nummer > 0)
                k.nachricht = True
                if z.empfang:
                    folge_lane = lane_von(pool, z.empfang.f[0])
                    z = z.empfang
                    if k.lane is not folge_lane:
                        wechsel(z.f[0], "Übergabe an " + folge_lane.name)
                    aufgabe(z.f[0], z.typ)
            nachrichten.append(Objekt(von=von, zu=k, name=c, nummer=nummer))
    z = None
    for k in knoten:
        if (k.sendet or k.typ == "sendTask") and not any(n.von is k for n in nachrichten):
            hinweise.append(f'Zeile {k.zeile.nr}: Zu "{k.name}" fehlt eine Zeile NACHRICHT. Es ist jetzt '
                            + ("ein einfaches Zwischenereignis." if k.sendet else "eine Aufgabe vom Typ Einfach."))
            k.sendet, k.typ = False, "task" if k.aufgabe else k.typ
    if not knoten or knoten[0].pool is not pools[0]:
        fehler("Der Prozess muss mit einem START beim Kunden beginnen")
    for p in pools:
        if not p.letzter or p.letzter.typ != "endEvent":
            fehler(f"Im Pool {p.name} fehlt eine Zeile ENDE")
    if not any(n.zu.pool is pools[0] for n in nachrichten):
        fehler("Es fehlt eine NACHRICHT an den Kunden")
    for p in pools[1:]:
        if not any(n.von.pool is p for n in nachrichten):
            hinweise.append(f"Der Pool {p.name} gibt kein Ergebnis weiter. Ergänze die NACHRICHT, mit der die anderen Pools es erhalten.")

    def nach_unten(n):
        return pools.index(n.zu.pool) > pools.index(n.von.pool)

    for p in pools:
        for l in p.lanes:
            # Gehen aus der Lane mehrere Nachrichten nach unten, brauchen sie Platz zwischen Aufgabe und Dokument
            l.abstand = 46 if any(n.nummer and n.von.lane is l and nach_unten(n) for n in nachrichten) else 24
            l.platz = 46 + l.abstand if any(k.dokumente for k in knoten if k.lane is l) else 0
            l.ueber, l.unter = (95, 95 + l.platz) if len(p.lanes) > 1 else (190, 190)
            if l.platz and p is pools[0] and l is p.lanes[-1]:  # Namen der Nachrichten bleiben unterhalb der Dokumente
                l.ueber, l.unter = 95, 237 + 2 * l.abstand

    def anordnen(mehr_ueber, mehr_unter):
        """Setzt die Höhen. Die Zugaben gelten für den Pool IT, über seiner ersten und unter seiner letzten Mittellinie."""
        y = 0
        for p in pools:
            p.y = y
            for l in p.lanes:
                l.y, l.mitte = y, l.ueber + (mehr_ueber if p is pools[1] and l is p.lanes[0] else 0)
                l.h = l.mitte + l.unter + (mehr_unter if p is pools[1] and l is p.lanes[-1] else 0)
                y += l.h
            p.h = y - p.y
            y += 10
        for k in knoten:
            k.my = k.lane.y + k.lane.mitte
            k.y = k.my - k.h // 2

    def stoerungen():
        """Bewertet, was die Namen der Nachrichten verdecken. ADONIS setzt sie rechts neben die Mitte der Linie."""
        punkte = 0
        for n in nachrichten:
            a, b = n.von, n.zu
            y0 = a.my + (a.h // 2 if b.my > a.my else -a.h // 2)
            if n.nummer:
                y0 += (1 if b.my > a.my else -1) * (44 - 12 * n.nummer)
            mitte = (y0 + b.my + (-b.h // 2 if b.my > a.my else b.h // 2)) / 2
            oben, unten, links, rechter = mitte - 45, mitte + 22, b.mx, b.mx + 108
            for k in knoten:
                if k.vor and k.vor.x < rechter and k.x > links and any(oben < y < unten for y in {k.my, k.vor.my}):
                    punkte += 1000
                if k not in (a, b) and k.x < rechter and k.x + k.b > links and k.y < unten and k.y + k.h > oben:
                    punkte += 1000
                kopf = k.my + 38 + k.lane.abstand
                if any(d.mx - 50 < rechter and d.mx + 50 > links and kopf < unten and kopf + 60 + 14 * min(3, umbruch(d.name, 17)) > oben
                       for d in k.dokumente):
                    punkte += 1000
            punkte += 60 * sum(mitte - 30 < rand < mitte + 14 for p in pools for l in p.lanes for rand in (l.y, l.y + l.h))
        return punkte

    # Nachrichten zwischen Kunde und Organisation laufen durch den Pool IT. Dessen Höhe wird so gewählt,
    # dass die Namen der Nachrichten keine Linie und kein Symbol verdecken.
    it, beste = pools[1].lanes, None
    for mehr_ueber in range(95 - it[0].ueber, 121, 5):
        for mehr_unter in range(95 + it[-1].platz - it[-1].unter, 181, 5):
            anordnen(mehr_ueber, mehr_unter)
            wert = stoerungen() + 2 * abs(mehr_ueber + mehr_unter) + abs(mehr_ueber), mehr_ueber, mehr_unter
            beste = min(beste or wert, wert)
    anordnen(*beste[1:])
    for k in knoten:
        kante, oben = k.my + 38, k.my + 38 + k.lane.abstand
        for d in k.dokumente:
            d.b, d.h, d.x, d.y, d.lh = 48, 56, d.mx - 24, oben, 14 * min(3, umbruch(d.name, 17))
            weg = [(d.mx, kante), (d.mx, oben)]
            if d.mx > k.x + 143:
                weg[:1] = [(k.x + 143, kante), (k.x + 143, kante + 12), (d.mx, kante + 12)]
            if d.quelle:
                k.aus.append(Objekt(id=d.quelle, ref="dataObjectReference_" + d.id, p=weg))
            for plan, verb in d.ziele:
                z = plan.k
                if z is k:
                    p = weg[::-1]
                else:
                    y = oben + 28 if d.kanal == "unten" else oben - 6
                    x = z.x + (34 if d.kanal == "unten" else 14)
                    start = [(d.x + 48, y)] if d.kanal == "unten" else [(d.mx + 14, oben), (d.mx + 14, y)]
                    p = start + [(x, y), (x, z.y if z.my > k.my else z.y + 76)]
                z.ein.append(Objekt(id=verb, ref="dataObjectReference_" + d.id, p=p))
    z = None

    def senkrecht(v, z):
        return [(v.mx, v.y + v.h), (v.mx, z.y)] if v.my < z.my else [(v.mx, v.y), (v.mx, z.y + z.h)]

    fluesse = []
    for k in knoten:
        v = k.vor
        if not v:
            continue
        if v.lane is k.lane:
            p = [(v.x + v.b, k.my), (k.x, k.my)]
        elif k.unter is v:
            p = senkrecht(v, k)
        else:
            p = [(v.x + v.b, v.my), (k.x - 24, v.my), (k.x - 24, k.my), (k.x, k.my)]
        fluesse.append(Objekt(id=k.fluss, von=v, zu=k, p=p))
    # Weitere Nachrichten derselben Aufgabe laufen versetzt durch die Lane zu einer eigenen Spalte
    for n in nachrichten:
        n.p = senkrecht(n.von, n.zu)
        if n.nummer:
            (_, y0), (_, y1) = n.p
            x, y = n.von.mx + (25 * n.nummer if n.von.aufgabe else 0), y0 + (1 if y1 > y0 else -1) * (44 - 12 * n.nummer)
            n.p = [(x, y0), (x, y), (n.zu.mx, y), (n.zu.mx, y1)]
    return Objekt(titel=titel, pools=pools, knoten=knoten, nachrichten=nachrichten, fluesse=fluesse, hinweise=hinweise,
                  breite=max(1830, rechts + 90))


def bpmn(m):
    kollab = uuid.uuid4()
    z = ['<?xml version="1.0" encoding="utf-8"?>',
         f'<definitions xmlns="{OMG}BPMN/20100524/MODEL" xmlns:adonis="{BOC}" xmlns:bpmn="{OMG}BPMN/20100524/MODEL" '
         f'xmlns:bpmndi="{OMG}BPMN/20100524/DI" xmlns:omgdc="{OMG}DD/20100524/DC" xmlns:omgdi="{OMG}DD/20100524/DI" '
         f'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" id="definition__{uuid.uuid4()}" '
         f'typeLanguage="http://www.w3.org/2001/XMLSchema" '
         f'xsi:schemaLocation="{OMG}BPMN/20100524/MODEL {OMG}BPMN/2.0/20100501/BPMN20.xsd" targetNamespace="{BOC}">',
         f'<collaboration id="Collaboration_{kollab}" name="{attr(m.titel)}" isClosed="false">']

    def attribut(name, typ, wert, mehr=""):
        return (f'<adonis:attribute name="{name}" type="{typ}" notebook="1" sourcelang="" novalue="0"{mehr}>'
                f'<adonis:value>{wert}</adonis:value><adonis:metavalue/></adonis:attribute>')

    def form(ident, x, y, b, h, mehr="", innen=""):
        z.append(f'<bpmndi:BPMNShape bpmnElement="{ident}"{mehr}><omgdc:Bounds x="{x}" y="{y}" width="{b}" '
                 f'height="{h}"/>{innen}</bpmndi:BPMNShape>')

    for p in m.pools:
        z.append(f'<participant processRef="process_{p.id}" name="{p.name}" id="_{p.id}"/>')
    for n in m.nachrichten:
        z.append(f'<messageFlow id="_{n.id}" name="{attr(n.name)}" sourceRef="_{n.von.id}" targetRef="_{n.zu.id}">'
                 '<extensionElements><adonis:connector>' + attribut("DISPLAY_DENOMNIATION", "BOOL", "true")
                 + attribut("REPRESENTATION_HAS_PROCESS", "ENUM", "automatisch", ' lang-independent="v0"')
                 + '</adonis:connector></extensionElements></messageFlow>')
    z.append('</collaboration>')
    for p in m.pools:
        z.append(f'<process name="{p.name}" id="process_{p.id}" isExecutable="false" isClosed="false" processType="None">')
        z.append(f'<laneSet id="laneSet_{p.id}">')
        for l in p.lanes:
            refs = "".join(f'<flowNodeRef>_{k.id}</flowNodeRef>' for k in m.knoten if k.lane is l)
            z.append(f'<lane name="{attr(l.name)}" id="_{l.id}">{refs}</lane>')
        z.append('</laneSet>')
        for k in (k for k in m.knoten if k.pool is p):
            innen = f'<documentation textFormat="text/plain">{escape(k.doku)}</documentation>' if k.doku else ""
            innen += f'<incoming>_{k.fluss}</incoming>' if k.vor else ""
            innen += f'<outgoing>_{k.nach.fluss}</outgoing>' if k.nach else ""
            innen += f'<messageEventDefinition id="messageEventDefinition_{k.id}"/>' if k.nachricht or k.sendet else ""
            innen += f'<timerEventDefinition id="timerEventDefinition_{k.id}"/>' if k.frist else ""
            ein, aus = k.ein, k.aus
            # Aufbau wie im ADONIS-Export
            if ein or aus:
                def satz(tag, liste):
                    refs = "".join(f"<{tag}Refs>{tag}_{a.id}</{tag}Refs>" for a in liste)
                    return f"<{tag[4:].lower()}Set>{refs}</{tag[4:].lower()}Set>"
                innen += "<ioSpecification>" + "".join(f'<dataInput id="dataInput_{a.id}"/>' for a in ein) + "".join(
                    f'<dataOutput id="dataOutput_{a.id}"/>' for a in aus) + satz("dataInput", ein) + satz("dataOutput", aus) + "</ioSpecification>"
            for a in ein:
                innen += (f'<dataInputAssociation id="_{a.id}"><sourceRef>{a.ref}</sourceRef>'
                          f'<targetRef>dataInput_{a.id}</targetRef></dataInputAssociation>')
            for a in aus:
                innen += (f'<dataOutputAssociation id="_{a.id}"><sourceRef>dataOutput_{a.id}</sourceRef>'
                          f'<targetRef>{a.ref}</targetRef></dataOutputAssociation>')
            mehr = ' isForCompensation="false"' if k.aufgabe else ""
            z.append(f'<{k.typ} name="{attr(k.name)}" id="_{k.id}"{mehr}>{innen}</{k.typ}>')
            for d in k.dokumente:
                z.append(f'<dataObjectReference id="dataObjectReference_{d.id}" name="{attr(d.name)}" dataObjectRef="_{d.objekt}"/>')
                if d.neu:
                    z.append(f'<dataObject name="{attr(d.name.split(" [")[0])}" id="_{d.objekt}"/>')
        for f in (f for f in m.fluesse if f.zu.pool is p):
            z.append(f'<sequenceFlow sourceRef="_{f.von.id}" targetRef="_{f.zu.id}" id="_{f.id}"/>')
        z.append('</process>')
    z.append(f'<bpmndi:BPMNDiagram id="BPMNDiagram_{uuid.uuid4()}"><bpmndi:BPMNPlane bpmnElement="Collaboration_{kollab}">')
    for p in m.pools:
        form("_" + p.id, 10, p.y, m.breite, p.h, ' isHorizontal="true"')
        for l in p.lanes:
            form("_" + l.id, 40, l.y, m.breite - 30, l.h, ' isHorizontal="true"')
    for k in m.knoten:
        # Beschriftung über das Ereignis, wenn unten eine Linie ankommt oder abgeht
        andere = [k.unter or k.vor, *(n.zu for n in m.nachrichten if n.von is k)]
        ly = k.y - 45 if any(a and a.my > k.my for a in andere) else k.y + 41
        # Kommt die Linie oben von links aus einer anderen Lane, steht die Beschriftung rechts neben ihr
        lx = k.mx - 36 if ly < k.y and k.vor and k.vor.my < k.my and k.unter is not k.vor else k.mx - 50
        form("_" + k.id, k.x, k.y, k.b, k.h, "", "" if k.aufgabe else
             f'<bpmndi:BPMNLabel><omgdc:Bounds x="{lx}" y="{ly}" width="100" height="40"/></bpmndi:BPMNLabel>')
        for d in k.dokumente:
            form("dataObjectReference_" + d.id, d.x, d.y, d.b, d.h, "",
                 f'<bpmndi:BPMNLabel><omgdc:Bounds x="{d.mx - 50}" y="{d.y + 60}" width="100" height="{d.lh}"/></bpmndi:BPMNLabel>')
    for f in m.fluesse + m.nachrichten + [v for k in m.knoten for v in k.ein + k.aus]:
        punkte = "".join(f'<omgdi:waypoint x="{x}" y="{y}"/>' for x, y in f.p)
        z.append(f'<bpmndi:BPMNEdge bpmnElement="_{f.id}">{punkte}</bpmndi:BPMNEdge>')
    z += ['</bpmndi:BPMNPlane></bpmndi:BPMNDiagram>', '</definitions>', '']
    return "\n".join(z)


def bpmn_js():
    """Bibliothek samt Lizenztext zum Einsetzen in die Seite, leer wenn sie fehlt."""
    ordner = SKILL / "assets" / "bpmn-js"
    try:
        code, stil, lizenz = ((ordner / n).read_text(encoding="utf-8") for n in
                              ("bpmn-navigated-viewer.production.min.js", "bpmn-js.css", "LICENSE"))
    except OSError:
        return ""
    return f"<!--\nbpmn-js\n{lizenz}-->\n<style>\n{stil}</style>\n<script>\n{code}\n</script>"


def dateiname(titel):
    for a, b in zip("äöüÄÖÜß", ("ae", "oe", "ue", "Ae", "Oe", "Ue", "ss")):
        titel = titel.replace(a, b)
    return "ADONIS_KOI_" + (re.sub(r"[^A-Za-z0-9]+", "_", titel).strip("_") or "Modell")


def uebergabe(ziel, seite):
    """Letzte Ausgabe des Skripts: was der Agent dem Nutzer in welcher Reihenfolge gibt."""
    print(f"""
ÜBERGABE: Beide Dateien jetzt im Chat zeigen, mit dem vorhandenen Werkzeug dafür, z. B. present_files oder SendUserFile.
Zwei getrennte Aufrufe nacheinander, nicht in einem Aufruf. Nur wenn es kein solches Werkzeug gibt, die Pfade nennen.
  1. Aufruf, nur diese Datei: {ziel.resolve()}
  2. Aufruf, nur diese Datei: {seite.resolve()}
  Die .html-Datei muss die letzte sein, sonst sieht der Nutzer kein Diagramm.

Ablauf und Annahmen, die schon in der Unterhaltung stehen, nicht wiederholen.
Die Schrittliste (.txt) weder bereitstellen noch erwähnen.
Letzte Zeile der Antwort: Erstellt mit BPMN ADONIS KOI, Version {VERSION}""")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("liste", type=Path)
    parser.add_argument("--version", action="version", version=f"BPMN ADONIS KOI {VERSION}")
    parser.add_argument("--ordner", type=Path, default=CHAT if CHAT.parent.is_dir() else Path("Create_BPMN"),
                        help="Zielordner, Standard: im Claude Chat der Ausgabeordner, sonst Create_BPMN")
    parser.add_argument("--ersetzen", action="store_true", help="vorhandene Dateien überschreiben")
    args = parser.parse_args()
    try:
        modell = lesen(args.liste.read_text(encoding="utf-8-sig"))
        ziel = args.ordner / (dateiname(modell.titel) + ".bpmn")
        seite = ziel.with_suffix(".html")
        for datei in (ziel, seite):
            if datei.exists() and not args.ersetzen:
                sys.exit(f"{datei} gibt es schon. Mit --ersetzen überschreiben oder anderen Ordner wählen.")
        inhalt = bpmn(modell)
        args.ordner.mkdir(parents=True, exist_ok=True)
        ziel.write_text(inhalt, encoding="utf-8")
        print(f"BPMN-Datei:    {ziel.resolve()}")
        for h in modell.hinweise:
            print(f"HINWEIS        {h}")
        html = (SKILL / "assets" / "vorschau.html").read_text(encoding="utf-8").replace("%%BPMN%%", inhalt)
        bibliothek = bpmn_js()
        seite.write_text(html.replace("<!--%%BPMN_JS%%-->", bibliothek), encoding="utf-8")
        print(f"Diagrammseite: {seite.resolve()}")
        print("Darstellung:   " + ("bpmn.io view" if bibliothek else "Offline view (SVG)"))
    except (Listenfehler, OSError, UnicodeDecodeError) as e:
        sys.exit(str(e))

    code = pruefe_bpmn.main([str(ziel)])
    if code == 0:
        uebergabe(ziel, seite)
    return code


if __name__ == "__main__":
    for strom in (sys.stdout, sys.stderr):
        if hasattr(strom, "reconfigure"):
            strom.reconfigure(encoding="utf-8")
    sys.exit(main())
