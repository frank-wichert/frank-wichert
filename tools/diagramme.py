#!/usr/bin/env python3
"""Erzeugt die Architekturbilder des Profils als SVG, je hell und dunkel.

Aufruf aus dem Repo-Wurzelverzeichnis:  python3 tools/diagramme.py
Schreibt nach assets/diagramme/ (README) und docs/assets/diagramme/ (Website).
Texte aendern: unten in den Funktionen bild_*; Farben: THEMEN.
Schriften: docs/fonts/*.woff2 (Newsreader, Jost; SIL OFL 1.1), werden auf die
benutzten Zeichen gekuerzt und eingebettet, weil ein SVG als <img> keine
externen Dateien laden darf.
"""
import base64, io, os, sys
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIELE = [os.path.join(WURZEL, "assets", "diagramme"), os.path.join(WURZEL, "docs", "assets", "diagramme")]
FONTS = os.path.join(WURZEL, "docs", "fonts")

THEMEN = {
    "hell": dict(bg="#f5f2ec", karte="#fbfaf7", rahmen="#f0ebe1", ink="#161513", soft="#4f4b44",
                 gold="#7d6129", gold_fl="#efe6d3", linie="#d6cdbb", pfeil="#8a857a", band="#161513", band_ink="#f5f2ec"),
    "dunkel": dict(bg="#141614", karte="#1d1f1c", rahmen="#191b18", ink="#f1ede4", soft="#c3bcad",
                   gold="#d4b26a", gold_fl="#2a261d", linie="#3a3a33", pfeil="#8f897c", band="#f1ede4", band_ink="#161513"),
}

SERIF = "'Newsreader', Georgia, 'Times New Roman', serif"
SANS = "'Jost', 'Helvetica Neue', Arial, sans-serif"


class Bild:
    def __init__(self, breite, hoehe, t):
        self.b, self.h, self.t = breite, hoehe, t
        self.teile = []
        self.zeichen = {"serif": set(), "sans": set()}

    def text(self, x, y, s, groesse=17, familie="sans", farbe="ink", gewicht=400, anker="start", abstand=0, kursiv=False):
        self.zeichen[familie].update(s)
        f = SERIF if familie == "serif" else SANS
        stil = ' font-style="italic"' if kursiv else ""
        ls = f' letter-spacing="{abstand}"' if abstand else ""
        self.teile.append(
            f'<text x="{x}" y="{y}" font-family="{f}" font-size="{groesse}" font-weight="{gewicht}" '
            f'fill="{self.t[farbe]}" text-anchor="{anker}"{ls}{stil}>{escape(s)}</text>')

    def rechteck(self, x, y, w, h, fuell="karte", rand="linie", r=14, staerke=1.2, strich=None):
        d = f' stroke-dasharray="{strich}"' if strich else ""
        self.teile.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{self.t[fuell]}" '
                          f'stroke="{self.t[rand]}" stroke-width="{staerke}"{d}/>')

    def pfeil(self, punkte, farbe="pfeil", strich=None):
        d = "M " + " L ".join(f"{x} {y}" for x, y in punkte)
        da = f' stroke-dasharray="{strich}"' if strich else ""
        self.teile.append(f'<path d="{d}" fill="none" stroke="{self.t[farbe]}" stroke-width="1.6"{da} marker-end="url(#spitze-{farbe})"/>')

    def bogen(self, d, farbe="gold", strich="6 6"):
        self.teile.append(f'<path d="{d}" fill="none" stroke="{self.t[farbe]}" stroke-width="1.6" stroke-dasharray="{strich}" marker-end="url(#spitze-{farbe})"/>')

    def kreis(self, x, y, r, fuell, rand=None):
        st = f' stroke="{self.t[rand]}" stroke-width="1.2"' if rand else ""
        self.teile.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{self.t[fuell]}"{st}/>')

    def karte(self, x, y, w, h, titel, zeilen, akzent=False, marke=None):
        self.rechteck(x, y, w, h, fuell="gold_fl" if akzent else "karte", rand="gold" if akzent else "linie")
        if akzent:
            self.teile.append(f'<rect x="{x}" y="{y + 14}" width="4" height="{h - 28}" rx="2" fill="{self.t["gold"]}"/>')
        self.text(x + 22, y + 36, titel, 21, "serif", "ink", 500)
        for i, z in enumerate(zeilen):
            self.text(x + 22, y + 64 + i * 24, z, 16, "sans", "soft")
        if marke:
            bw = 14 + len(marke) * 8.6
            self.rechteck(x + w - bw - 16, y + 18, bw, 26, fuell="gold", rand="gold", r=13, staerke=0)
            self.text(x + w - bw / 2 - 16, y + 36, marke, 12.5, "sans", "band_ink", 600, "middle", 1.2)

    def kopf(self, eyebrow, titel, unter=None):
        self.text(48, 58, eyebrow.upper(), 13, "sans", "gold", 600, abstand=2.4)
        self.text(48, 100, titel, 34, "serif", "ink", 500)
        if unter:
            self.text(48, 132, unter, 17, "sans", "soft", 400)

    def fuss(self, s):
        self.teile.append(f'<line x1="48" y1="{self.h - 52}" x2="{self.b - 48}" y2="{self.h - 52}" stroke="{self.t["linie"]}" stroke-width="1"/>')
        self.text(48, self.h - 24, s, 14.5, "sans", "soft", 500, abstand=0.4)
        self.text(self.b - 48, self.h - 24, "DARC Management UG", 14.5, "serif", "gold", 500, "end", kursiv=True)

    def svg(self, titel_a11y):
        css = []
        for familie, datei, name in (("serif", "newsreader.woff2", "Newsreader"), ("sans", "jost.woff2", "Jost")):
            if self.zeichen[familie]:
                css.append(f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{schrift(datei, self.zeichen[familie])}) format('woff2');}}")
        marker = "".join(
            f'<marker id="spitze-{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{self.t[n]}"/></marker>' for n in ("pfeil", "gold"))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.b} {self.h}" width="{self.b}" height="{self.h}" '
                f'role="img" aria-label="{escape(titel_a11y)}">\n<title>{escape(titel_a11y)}</title>\n'
                f'<defs><style>{"".join(css)}</style>{marker}</defs>\n'
                f'<rect width="{self.b}" height="{self.h}" rx="20" fill="{self.t["bg"]}"/>\n' + "\n".join(self.teile) + "\n</svg>\n")


def schrift(datei, zeichen):
    f = TTFont(os.path.join(FONTS, datei))
    opt = subset.Options()
    opt.flavor = "woff2"
    opt.layout_features = ["kern", "liga"]
    opt.name_IDs = ["*"]
    s = subset.Subsetter(opt)
    s.populate(text="".join(sorted(zeichen)) + " ")
    s.subset(f)
    puffer = io.BytesIO()
    f.flavor = "woff2"
    f.save(puffer)
    return base64.b64encode(puffer.getvalue()).decode()


def bild_architektur(t):
    b = Bild(1200, 860, t)
    b.kopf("Architektur", "DARION-AI-Core: souveräne KI auf eigener Hardware",
           "Eigene Server, eigener GPU-Pool, offene Modelle lokal. Darauf entsteht DARION-AI_v2.")
    # Zugang
    for i, (titel, unter) in enumerate((("Nutzer", "Pilotkunden · Team"), ("Zugang", "WAF · Zero-Trust"), ("Reverse-Proxy", "TLS"))):
        x = 48 + i * 392
        b.rechteck(x, 168, 320, 62, r=31)
        b.text(x + 30, 206, titel, 20, "serif", "ink", 500)
        b.text(x + 296, 205, unter, 15, "sans", "soft", 400, "end")
        if i < 2:
            b.pfeil([(x + 324, 199), (x + 388, 199)])
    b.pfeil([(1048, 234), (1048, 262)])
    # Anwendung
    b.karte(48, 266, 1104, 92, "DARION-AI_v2 · Business OS im Neuaufbau",
            ["CRM, Projekte, Wissen, Abrechnung · Mandantentrennung per FORCE RLS · alle Funktionen über MCP"], akzent=True)
    b.pfeil([(420, 362), (420, 400)])
    b.pfeil([(976, 362), (976, 400)])
    # Core
    b.rechteck(48, 404, 744, 300, fuell="rahmen", rand="linie", r=18, strich="5 5")
    b.text(72, 436, "DARION-AI-CORE · VIER EIGENE SERVER · MESH-VPN", 13, "sans", "gold", 600, abstand=2.2)
    kacheln = (("Kern", ["TINA · Wissensspeicher"]), ("Kommunikation", ["WICONU · Ende-zu-Ende"]),
               ("Coding", ["Werkbank · Forgejo · CI"]), ("Test", ["Staging · Abnahme"]))
    for i, (ti, ze) in enumerate(kacheln):
        x = 72 + (i % 2) * 352
        y = 456 + (i // 2) * 120
        b.karte(x, y, 328, 104, ti, ze, akzent=(ti == "Kern"))
    # GPU
    b.rechteck(824, 404, 328, 300, fuell="rahmen", rand="linie", r=18, strich="5 5")
    b.text(848, 436, "GPU-POOL", 13, "sans", "gold", 600, abstand=2.2)
    b.karte(848, 456, 280, 104, "Inferenz", ["offene Modelle lokal", "kein Cloud-Fallback"])
    b.karte(848, 576, 280, 104, "WYPS79", ["eigenes Modell · Training,", "Tuning, Evaluation"], akzent=True, marke="IM TRAINING")
    b.pfeil([(795, 554), (821, 554)])
    b.pfeil([(988, 564), (988, 572)])
    # Querbaender
    for i, (ti, ze) in enumerate((("Sicherheit", "Vault · OIDC · MFA · Passkeys · verschlüsselte Datenträger"),
                                  ("Betrieb", "Totmannschalter je Automat · Backup · Monitoring"))):
        x = 48 + i * 560
        b.rechteck(x, 724, 544, 64, fuell="karte", rand="linie", r=14)
        b.text(x + 22, 763, ti, 20, "serif", "ink", 500)
        b.text(x + 140, 762, ze, 15, "sans", "soft")
    b.fuss("Kein Cloud-Fallback · Betrieb in Deutschland · Mandantentrennung in der Datenbank")
    return b.svg("Architektur DARION-AI-Core: Zugang, DARION-AI_v2, vier eigene Server, GPU-Pool mit WYPS79, Sicherheit und Betrieb")


def bild_tina(t):
    b = Bild(1200, 560, t)
    b.kopf("TINA", "Vom Auftrag zum Pull-Request", "Gewaltenteilung: wer baut, prüft nicht. Wer prüft, gibt nicht frei.")
    schritte = (("Auftrag", ["im Chat"]), ("TINA", ["plant und", "verteilt"]), ("Umsetzung", ["Modelle in der", "Werkbank"]),
                ("Prüfung", ["unabhängiges", "zweites Modell"]), ("Freigabe", ["Schranke,", "Mensch entscheidet"]),
                ("Pull-Request", ["kein", "Auto-Merge"]))
    w, gap = 164, 24
    for i, (ti, ze) in enumerate(schritte):
        x = 48 + i * (w + gap)
        akz = ti in ("TINA", "Freigabe")
        b.rechteck(x, 196, w, 176, fuell="gold_fl" if akz else "karte", rand="gold" if akz else "linie")
        b.kreis(x + 34, 236, 18, "gold" if akz else "bg", rand=None if akz else "linie")
        b.text(x + 34, 241.5, f"{i + 1:02d}", 13.5, "sans", "band_ink" if akz else "gold", 600, "middle")
        b.text(x + 18, 296, ti, 21, "serif", "ink", 500)
        for j, z in enumerate(ze):
            b.text(x + 18, 324 + j * 22, z, 15.5, "sans", "soft")
        if i < len(schritte) - 1:
            b.pfeil([(x + w + 2, 284), (x + w + gap - 2, 284)])
    xu, xp = 48 + 2 * (w + gap), 48 + 3 * (w + gap)
    b.bogen(f"M {xp + w / 2} 376 C {xp + w / 2} 422, {xu + w / 2} 422, {xu + w / 2} 380")
    b.text((xu + xp + w) / 2, 446, "Befunde gehen zurück", 15, "sans", "gold", 500, "middle")
    b.fuss("Lokale Modelle auf eigener Hardware · jede Änderung nachvollziehbar als Pull-Request")
    return b.svg("TINA: Auftrag im Chat, Planung, Umsetzung, unabhängige Prüfung, Freigabe durch den Menschen, Pull-Request")


def bild_wyps79(t):
    b = Bild(1200, 640, t)
    b.kopf("WYPS79", "Eigenes Sprachmodell: der Trainingskreislauf",
           "Von Grund auf selbst trainiert, ohne fremde Gewichte und ohne Basismodell eines Drittanbieters.")
    stufen = (
        ("Eigener Korpus", ["15 deutschsprachige Quellen", "geprüft und freigegeben"], False, None),
        ("Training", ["Stufe 1: 125 M Parameter", "Stufe 2: 1 B, geplant"], True, "IM TRAINING"),
        ("Prüfung", ["Evaluation · WYPS79-SEC", "Prüfsatz getrennt verwahrt"], False, None),
        ("Einsatz", ["nach Freigabe in", "TINA und DARION-AI_v2"], False, None),
    )
    w, gap = 252, 32
    for i, (ti, ze, akz, marke) in enumerate(stufen):
        x = 48 + i * (w + gap)
        b.karte(x, 190, w, 150, ti, [], akzent=akz, marke=marke)
        for j, z in enumerate(ze):
            b.text(x + 22, 262 + j * 26, z, 16, "sans", "soft")
        b.text(x + 22, 322, f"Schritt {i + 1}", 13, "sans", "gold", 600, abstand=1.6)
        if i < len(stufen) - 1:
            b.pfeil([(x + w + 3, 265), (x + w + gap - 3, 265)])
    b.bogen("M 1029 344 C 1029 418, 174 418, 174 348")
    b.text(600, 450, "Geprüfte Ergebnisse eigener Projekte fließen zurück in den Korpus", 16, "sans", "gold", 500, "middle")
    b.rechteck(48, 482, 1104, 70, fuell="band", rand="band", r=14, staerke=0)
    b.text(76, 524, "Leitplanken", 20, "serif", "band_ink", 500)
    b.text(214, 523, "keine fremden Gewichte · keine Ausgaben fremder Modelle · harte Abnahmegrenzen · eigener Tokenizer ab Stufe 2", 15, "sans", "band_ink")
    b.fuss("Training auf eigenem GPU-Pool · Checkpoints gesichert · Totmannschalter je Lauf")
    return b.svg("WYPS79: eigener Korpus, Training von Grund auf, Prüfung mit WYPS79-SEC, Einsatz; Ergebnisse fließen zurück")


def main():
    for ziel in ZIELE:
        os.makedirs(ziel, exist_ok=True)
    n = 0
    for name, fn in (("architektur", bild_architektur), ("tina", bild_tina), ("wyps79", bild_wyps79)):
        for thema, t in THEMEN.items():
            inhalt = fn(t)
            for ziel in ZIELE:
                with open(os.path.join(ziel, f"{name}-{thema}.svg"), "w", encoding="utf-8") as f:
                    f.write(inhalt)
            n += 1
    print(f"{n} Bilder je Ziel geschrieben")


if __name__ == "__main__":
    sys.exit(main())
