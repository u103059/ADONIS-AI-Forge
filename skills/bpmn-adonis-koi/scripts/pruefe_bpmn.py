#!/usr/bin/env python3
"""Prüft ein KOI-Modell (Pools Kunde, IT und Organisation) auf die Regeln dieses Skills.

Aufruf:      python3 pruefe_bpmn.py MODELL.bpmn [WEITERE.bpmn ...]
Exit-Code:   0 = keine Fehler, 1 = Fehler gefunden, 2 = falscher Aufruf

Das Skript liest nur und ersetzt keinen Testimport in ADONIS.
"""
import re
import sys
import xml.etree.ElementTree as ET

BPMN = "{http://www.omg.org/spec/BPMN/20100524/MODEL}"
BPMNDI = "{http://www.omg.org/spec/BPMN/20100524/DI}"
DC = "{http://www.omg.org/spec/DD/20100524/DC}"
DI = "{http://www.omg.org/spec/DD/20100524/DI}"
ADONIS = "{http://www.boc-group.com}"
BOC = "http://www.boc-group.com"

POOLS = ["Kunde", "IT", "Organisation"]  # von oben nach unten
UUID = r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}"
PREFIX = {"definitions": "definition__", "collaboration": "Collaboration_",
          "process": "process_", "laneSet": "laneSet_",
          "dataObjectReference": "dataObjectReference_", "dataInput": "dataInput_", "dataOutput": "dataOutput_"}
TASKS = {"task", "userTask", "manualTask", "serviceTask", "sendTask", "receiveTask", "businessRuleTask", "scriptTask"}
DATA = {"dataObjectReference", "dataStoreReference"}
EVENTS = {"startEvent", "endEvent", "intermediateThrowEvent", "intermediateCatchEvent"}
# Kinder eines Prozesses, die keine Ablaufelemente sind
NEUTRAL = {"laneSet", "sequenceFlow", "documentation", "extensionElements",
           "textAnnotation", "association", "dataObject", "dataObjectReference",
           "dataStoreReference"}
PLACEHOLDER = re.compile(r"\[[A-ZÄÖÜ][A-ZÄÖÜ0-9_]*\]")


def local(el):
    return el.tag.rsplit("}", 1)[-1]


def label(el):
    return f"{local(el)} \"{el.get('name') or el.get('id')}\""


class Check:
    def __init__(self, path):
        self.path, self.errors, self.warnings = path, [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def run(self):
        try:
            with open(self.path, "rb") as f:
                self.root = ET.fromstring(f.read())
        except OSError as e:
            return self.err(f"Datei nicht lesbar: {e}")
        except ET.ParseError as e:
            return self.err(f"Kein gültiges XML: {e}")
        if self.root.tag != BPMN + "definitions":
            return self.err("Wurzelelement ist kein BPMN-definitions im BPMN-2.0-Namespace")
        self.general()
        collab = self.root.find(BPMN + "collaboration")
        if collab is None:
            return self.err("collaboration fehlt")
        self.pools(collab)
        self.messages(collab)
        self.diagram(collab)

    # --- Kopf, IDs, Platzhalter -------------------------------------------
    def general(self):
        if self.root.get("targetNamespace") != BOC:
            self.err(f"targetNamespace muss {BOC} sein")
        seen = set()
        for el in self.root.iter():
            texts = [el.text or ""] + list(el.attrib.values())
            for t in texts:
                for m in PLACEHOLDER.findall(t):
                    self.err(f"Platzhalter {m} in {local(el)} nicht ersetzt")
            i = el.get("id")
            if not i:
                continue
            if i in seen:
                self.err(f"ID doppelt vergeben: {i}")
            seen.add(i)
            if el.tag.startswith(BPMN) and not local(el).endswith("EventDefinition"):
                if not re.fullmatch(PREFIX.get(local(el), "_") + UUID, i):
                    self.err(f"{label(el)}: ID \"{i}\" nicht im Format "
                             f"{PREFIX.get(local(el), '_')}[UUID]")

    # --- Pools, Lanes, Ablauf ---------------------------------------------
    def pools(self, collab):
        self.node, self.pool_of, self.lane_of = {}, {}, {}
        self.flows, self.lanes, self.order, self.extra, self.links = [], {}, {}, {}, []
        parts = collab.findall(BPMN + "participant")
        names = [p.get("name") for p in parts]
        if sorted(n or "" for n in names) != sorted(POOLS):
            self.err(f"Erwartet genau die Pools Kunde, IT und Organisation, gefunden: {names}")
        procs = {p.get("id"): p for p in self.root.findall(BPMN + "process")}
        for part in parts:
            proc = procs.pop(part.get("processRef"), None)
            if proc is None:
                self.err(f"Pool {part.get('name')}: processRef fehlt oder zeigt ins Leere")
            else:
                self.process(part.get("name"), proc)
        for i in procs:
            self.err(f"Prozess {i} gehört zu keinem Pool")

    def process(self, pool, proc):
        for k, v in (("isExecutable", "false"), ("isClosed", "false"), ("processType", "None")):
            if proc.get(k) != v:
                self.err(f"Pool {pool}: Prozessattribut {k} muss \"{v}\" sein")
        nodes = {}
        for el in proc:
            if not el.tag.startswith(BPMN) or local(el) in NEUTRAL:
                continue
            if local(el) not in TASKS | EVENTS:
                self.err(f"Pool {pool}: {label(el)} ist in KOI-Modellen nicht vorgesehen")
            nodes[el.get("id")] = el
            self.pool_of[el.get("id")] = pool
        self.node.update(nodes)
        self.extras(pool, proc, nodes)

        lanes = proc.findall(f"{BPMN}laneSet/{BPMN}lane")
        self.lanes[pool] = lanes
        if not lanes:
            self.err(f"Pool {pool}: keine Lane vorhanden")
        for lane in lanes:
            if not (lane.get("name") or "").strip():
                self.err(f"Pool {pool}: Lane ohne Namen")
            refs = [(r.text or "").strip() for r in lane.findall(BPMN + "flowNodeRef")]
            if not refs:
                self.warn(f"Lane \"{lane.get('name')}\" ist leer")
            for r in refs:
                if r not in nodes:
                    self.err(f"Lane \"{lane.get('name')}\": flowNodeRef {r} zeigt ins Leere")
                elif r in self.lane_of:
                    self.err(f"{label(nodes[r])} steht in mehreren Lanes")
                else:
                    self.lane_of[r] = lane.get("id")
        for i, el in nodes.items():
            if i not in self.lane_of:
                self.err(f"{label(el)} ist keiner Lane zugeordnet")
            self.content(el)

        for kind in ("startEvent", "endEvent"):
            n = sum(local(e) == kind for e in nodes.values())
            if n != 1:
                self.err(f"Pool {pool}: genau ein {kind} erwartet, gefunden: {n}")
        self.sequence(pool, proc, nodes)

    def extras(self, pool, proc, nodes):
        """Dokumente, Datenspeicher und Anmerkungen samt ihren Verbindungen."""
        extra = {e.get("id"): e for e in proc if local(e) in DATA or local(e) == "textAnnotation"}
        objects = {e.get("id") for e in proc.findall(BPMN + "dataObject")}
        links = [(a, a.get("sourceRef"), a.get("targetRef")) for a in proc.findall(BPMN + "association")]
        for i, el in nodes.items():
            for a in el.findall(BPMN + "dataInputAssociation"):
                links.append((a, (a.findtext(BPMN + "sourceRef") or "").strip(), i))
            for a in el.findall(BPMN + "dataOutputAssociation"):
                links.append((a, i, (a.findtext(BPMN + "targetRef") or "").strip()))
            # Jede Verbindung braucht ihren Eintrag in ioSpecification
            io = el.find(BPMN + "ioSpecification")
            for kind, end in (("Input", "targetRef"), ("Output", "sourceRef")):
                have = [d.get("id") for d in io.findall(BPMN + "data" + kind)] if io is not None else []
                want = [(a.findtext(BPMN + end) or "").strip() for a in el.findall(f"{BPMN}data{kind}Association")]
                if sorted(have) != sorted(want):
                    self.err(f"{label(el)}: data{kind} in ioSpecification passt nicht zu den Verbindungen")
        used = set()
        for a, s, t in links:
            if not (s in nodes and t in extra or s in extra and t in nodes):
                self.err(f"Pool {pool}: {local(a)} {a.get('id')} verbindet kein Element mit Dokument, Speicher oder Anmerkung")
            used |= {s, t}
            self.links.append((a, s, t))
        for i, e in extra.items():
            text = e.get("name") if local(e) in DATA else e.findtext(BPMN + "text")
            if not (text or "").strip():
                self.err(f"Pool {pool}: {local(e)} {i} hat keinen Text")
            if local(e) == "dataObjectReference" and e.get("dataObjectRef") not in objects:
                self.err(f"{label(e)}: dataObjectRef zeigt ins Leere")
            if i not in used:
                self.err(f"{label(e)} ist mit keinem Element verbunden")
        self.extra.update({i: (e, pool) for i, e in extra.items()})

    def content(self, el):
        name = (el.get("name") or "").strip()
        if not name:
            self.err(f"{label(el)} hat keinen Namen")
        if local(el) not in TASKS:
            return
        doc = el.find(BPMN + "documentation")
        text = (doc.text or "").strip() if doc is not None else ""
        if not text:
            self.err(f"{label(el)}: Dokumentation fehlt")
        elif text.rstrip(".").lower() == name.lower():
            self.err(f"{label(el)}: Dokumentation wiederholt nur den Namen")
        elif list(el).index(doc) != 0:
            self.err(f"{label(el)}: documentation muss das erste Kindelement sein")

    def sequence(self, pool, proc, nodes):
        out, inc = {}, {}
        for f in proc.findall(BPMN + "sequenceFlow"):
            s, t, i = f.get("sourceRef"), f.get("targetRef"), f.get("id")
            if s not in nodes or t not in nodes:
                self.err(f"Pool {pool}: Sequenzfluss {i} verlässt den Pool oder zeigt ins Leere")
                continue
            self.flows.append(f)
            out.setdefault(s, []).append((i, t))
            inc.setdefault(t, []).append((i, s))
            a, b = nodes[s], nodes[t]
            if self.lane_of.get(s) != self.lane_of.get(t) and local(b) not in EVENTS:
                self.err(f"Lane-Wechsel von {label(a)} zu {label(b)} ohne Zwischenereignis "
                         "in der übernehmenden Lane")
        for i, el in nodes.items():
            for tag, have in (("incoming", inc), ("outgoing", out)):
                refs = sorted((r.text or "").strip() for r in el.findall(BPMN + tag))
                real = sorted(x for x, _ in have.get(i, []))
                if refs != real:
                    self.err(f"{label(el)}: {tag} passt nicht zu den Sequenzflüssen")
                if len(real) > 1:
                    self.err(f"{label(el)}: mehr als ein Sequenzfluss ({tag}), "
                             "der Ablauf muss linear sein")
        start = next((i for i, e in nodes.items() if local(e) == "startEvent"), None)
        path = []
        while start is not None and start not in path:
            path.append(start)
            nxt = out.get(start)
            start = nxt[0][1] if nxt else None
        for i, el in nodes.items():
            if i not in path:
                self.err(f"{label(el)} ist vom Startereignis aus nicht erreichbar")
        if path and local(nodes[path[-1]]) != "endEvent":
            self.err(f"Pool {pool}: Ablauf endet bei {label(nodes[path[-1]])} "
                     "statt bei einem Endereignis")
        self.order[pool] = path

    # --- Nachrichtenflüsse --------------------------------------------------
    def messages(self, collab):
        dirs, targets, sources = set(), set(), set()
        for m in collab.findall(BPMN + "messageFlow"):
            s, t = m.get("sourceRef"), m.get("targetRef")
            if s not in self.node or t not in self.node:
                self.err(f"{label(m)}: Quelle oder Ziel fehlt")
                continue
            self.flows.append(m)
            targets.add(t)
            sources.add(s)
            a, b = self.pool_of[s], self.pool_of[t]
            if a == b:
                self.err(f"{label(m)} verbindet Elemente im selben Pool")
            dirs.add((a, b))
            if not (m.get("name") or "").strip():
                self.err(f"Nachrichtenfluss {m.get('id')} hat keinen Namen")
            if m.find(f"{BPMN}extensionElements/{ADONIS}connector") is None:
                self.warn(f"{label(m)}: adonis:connector fehlt")
        for pool in POOLS:
            if not any(b == pool for _, b in dirs):
                self.err(f"Kein Nachrichtenfluss zum Pool {pool}")
            if not any(a == pool for a, _ in dirs):
                (self.err if pool == "Kunde" else self.warn)(f"Kein Nachrichtenfluss vom Pool {pool}")
        for i, el in self.node.items():
            message = el.find(BPMN + "messageEventDefinition") is not None
            receives = local(el) == "receiveTask" or local(el) in ("startEvent", "intermediateCatchEvent") and message
            sends = local(el) == "sendTask" or local(el) in ("endEvent", "intermediateThrowEvent") and message
            if local(el) == "intermediateCatchEvent" and not message and el.find(BPMN + "timerEventDefinition") is None:
                self.err(f"{label(el)} wartet weder auf eine Nachricht noch auf eine Frist")
            if sends and i not in sources:
                self.err(f"{label(el)} soll eine Nachricht senden, hat aber keinen Nachrichtenfluss")
            if i in sources and not sends and local(el) not in TASKS - {"receiveTask"}:
                self.err(f"{label(el)} kann keine Nachricht senden")
            if receives and i not in targets:
                self.err(f"{label(el)} wartet auf eine Nachricht, erhält aber keine")
            if i in targets and not receives:
                self.warn(f"{label(el)} empfängt eine Nachricht, ist aber kein "
                          "Nachrichtenereignis")

    # --- Diagramm -------------------------------------------------------------
    def diagram(self, collab):
        shapes, edges = {}, {}
        for s in self.root.iter(BPMNDI + "BPMNShape"):
            b = s.find(DC + "Bounds")
            try:
                box = tuple(float(b.get(k)) for k in ("x", "y", "width", "height"))
            except (AttributeError, TypeError, ValueError):
                self.err(f"BPMNShape zu {s.get('bpmnElement')}: Bounds fehlen oder sind ungültig")
                continue
            if s.get("bpmnElement") in shapes:
                self.err(f"Mehrere BPMNShape zu {s.get('bpmnElement')}")
            shapes[s.get("bpmnElement")] = (box, s)
        for e in self.root.iter(BPMNDI + "BPMNEdge"):
            try:
                pts = [(float(w.get("x")), float(w.get("y"))) for w in e.findall(DI + "waypoint")]
            except (TypeError, ValueError):
                pts = []
            if len(pts) < 2:
                self.err(f"BPMNEdge zu {e.get('bpmnElement')}: weniger als zwei gültige Wegpunkte")
            edges[e.get("bpmnElement")] = pts

        ids = {el.get("id") for el in self.root.iter() if el.get("id")}
        for ref in list(shapes) + list(edges):
            if ref not in ids:
                self.err(f"Diagrammeintrag verweist auf unbekanntes Element {ref}")
        parts = {p.get("name"): p for p in collab.findall(BPMN + "participant")}
        containers = list(parts.values()) + [l for ls in self.lanes.values() for l in ls]
        for el in containers + list(self.node.values()) + [e for e, _ in self.extra.values()]:
            if el.get("id") not in shapes:
                self.err(f"{label(el)} fehlt im Diagramm")
        for f in self.flows + [a for a, _, _ in self.links]:
            if f.get("id") not in edges:
                self.err(f"{label(f)} fehlt im Diagramm")

        for el in containers:
            s = shapes.get(el.get("id"))
            if s and s[1].get("isHorizontal") != "true":
                self.err(f"{label(el)}: isHorizontal muss \"true\" sein")
        self.layout_pools(parts, shapes)
        self.layout_nodes(shapes)
        self.layout_edges(shapes, edges)

    def layout_pools(self, parts, shapes):
        box = {n: shapes[p.get("id")][0] for n, p in parts.items() if p.get("id") in shapes}
        for a, b in zip(POOLS, POOLS[1:]):
            if a in box and b in box:
                k, o = box[a], box[b]
                if k[1] + k[3] > o[1]:
                    self.err(f"Pool {a} muss vollständig über dem Pool {b} liegen")
                if (k[0], k[2]) != (o[0], o[2]):
                    self.warn("Pools sind nicht gleich breit oder nicht bündig")
        for pool, lanes in self.lanes.items():
            lb = sorted((shapes[l.get("id")][0] for l in lanes if l.get("id") in shapes),
                        key=lambda b: b[1])
            if pool not in box or not lb:
                continue
            p, y = box[pool], box[pool][1]
            for b in lb:
                if b[1] != y or b[0] != p[0] + 30 or b[2] != p[2] - 30:
                    self.err(f"Pool {pool}: Lanes füllen den Pool nicht lückenlos aus")
                    break
                y += b[3]
            else:
                if y != p[1] + p[3]:
                    self.err(f"Pool {pool}: Summe der Lanehöhen entspricht nicht der Poolhöhe")

    def layout_nodes(self, shapes):
        rows, middle = {}, {}
        for i, el in self.node.items():
            if i not in shapes:
                continue
            x, y, w, h = shapes[i][0]
            want = (151, 76) if local(el) in TASKS else (36, 36)
            if (w, h) != want:
                self.err(f"{label(el)}: Größe {w:g}×{h:g} statt {want[0]}×{want[1]}")
            lane = shapes.get(self.lane_of.get(i))
            if lane:
                lx, ly, lw, lh = lane[0]
                if x < lx or y < ly or x + w > lx + lw or y + h > ly + lh:
                    self.err(f"{label(el)} liegt außerhalb seiner Lane")
                elif abs((y + h / 2) - middle.setdefault(self.lane_of.get(i), y + h / 2)) > 1:
                    self.err(f"{label(el)} liegt nicht auf einer Linie mit den anderen Elementen seiner Lane")
            rows.setdefault(self.lane_of.get(i), []).append((x, x + w, el))
        for row in rows.values():
            row.sort(key=lambda r: r[0])
            for a, b in zip(row, row[1:]):
                gap = b[0] - a[1]
                if gap < 0:
                    self.err(f"{label(a[2])} und {label(b[2])} überlappen")
                elif gap < 60:
                    self.warn(f"Nur {gap:g} px zwischen {label(a[2])} und {label(b[2])}")
        boxes = {i: shapes[i][0] for i in list(self.node) + list(self.extra) if i in shapes}
        for i, (e, pool) in self.extra.items():
            if i not in boxes:
                continue
            x, y, w, h = boxes[i]
            if not any(lx <= x and ly <= y and x + w <= lx + lw and y + h <= ly + lh for lx, ly, lw, lh in
                       (shapes[l.get("id")][0] for l in self.lanes[pool] if l.get("id") in shapes)):
                self.err(f"{label(e)} liegt außerhalb der Lanes seines Pools")
            for j, (a, b, c, d) in boxes.items():
                if i != j and x < a + c and a < x + w and y < b + d and b < y + h:
                    self.err(f"{label(e)} überlappt ein anderes Element")
        for path in self.order.values():
            xs = [(shapes[i][0][0] + shapes[i][0][2] / 2, i) for i in path if i in shapes]
            for a, b in zip(xs, xs[1:]):
                if b[0] < a[0] - 1:
                    self.err(f"{label(self.node[b[1]])} steht links von seinem Vorgänger")

    def layout_edges(self, shapes, edges):
        def touches(p, b):
            x, y, w, h = b
            inside = x - 1 <= p[0] <= x + w + 1 and y - 1 <= p[1] <= y + h + 1
            core = x + 1 < p[0] < x + w - 1 and y + 1 < p[1] < y + h - 1
            return inside and not core

        ends = {**self.node, **{i: e for i, (e, _) in self.extra.items()}}
        boxes = {i: shapes[i][0] for i in ends if i in shapes}
        for a, s, t in self.links:
            pts = edges.get(a.get("id")) or []
            if len(pts) > 1 and not all(i not in shapes or touches(p, shapes[i][0]) for p, i in ((pts[0], s), (pts[-1], t))):
                self.err(f"{local(a)} {a.get('id')} beginnt oder endet nicht am Rand seiner Elemente")
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                for i, (x, y, w, h) in boxes.items():
                    if i not in (s, t) and min(x1, x2) < x + w and max(x1, x2) > x and min(y1, y2) < y + h and max(y1, y2) > y:
                        self.warn(f"Verbindung eines Dokuments verläuft durch {label(ends[i])}")
        for f in self.flows:
            pts = edges.get(f.get("id")) or []
            if len(pts) < 2:
                continue
            for p, k, word in ((pts[0], "sourceRef", "beginnt"), (pts[-1], "targetRef", "endet")):
                s = shapes.get(f.get(k))
                if s and not touches(p, s[0]):
                    self.err(f"{label(f)} {word} nicht am Rand von {label(self.node[f.get(k)])}")
            for i, el in [*self.node.items(), *((i, e) for i, (e, _) in self.extra.items())]:
                if i in (f.get("sourceRef"), f.get("targetRef")) or i not in shapes:
                    continue
                x, y, w, h = shapes[i][0]
                for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                    # Für die üblichen waagerechten und senkrechten Linien exakt
                    if (x1 == x2 or y1 == y2) and \
                            max(min(x1, x2), x) < min(max(x1, x2), x + w) + (x1 == x2) and \
                            max(min(y1, y2), y) < min(max(y1, y2), y + h) + (y1 == y2):
                        self.warn(f"{label(f)} verläuft durch {label(el)}")
                        break


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    failed = False
    for path in argv:
        c = Check(path)
        c.run()
        print(f"{path}: {len(c.errors)} Fehler, {len(c.warnings)} Warnungen")
        for m in c.errors:
            print(f"  FEHLER   {m}")
        for m in c.warnings:
            print(f"  WARNUNG  {m}")
        failed |= bool(c.errors)
    return int(failed)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
