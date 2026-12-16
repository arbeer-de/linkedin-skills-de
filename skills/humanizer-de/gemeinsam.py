"""
gemeinsam.py - was humanize_de.py und detect_de.py beide brauchen:
Liste laden, Muster bauen, deutsche Sätze zählen, ohne an "z. B." oder
"3. Dezember" einen Satz zu beenden.

Abgeleitet von li-human (Jake Schincariol, MIT). Siehe LICENSE.
"""

import json
import os
import re

HIER = os.path.dirname(os.path.abspath(__file__))
LISTE = os.path.join(HIER, "floskeln.json")

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SATZ_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORT_RE = re.compile(r"[A-Za-zÄÖÜäöüß]+(?:['’-][A-Za-zÄÖÜäöüß]+)*")

# Abkürzungen, deren Punkt keinen Satz beendet.
ABKUERZUNGEN = [
    "z. B.", "z.B.", "d. h.", "d.h.", "u. a.", "u.a.", "v. a.", "z. T.",
    "o. ä.", "u. ä.", "bzw.", "ca.", "Nr.", "Dr.", "Prof.", "St.", "Sr.",
    "Hl.", "usw.", "etc.", "vgl.", "ggf.", "inkl.", "evtl.", "Str.", "Tel.",
    "geb.", "sog.", "Jh.", "Mio.", "Mrd.", "Abs.", "Art.", "bspw.", "zzgl.",
]
MONATE = ("Januar|Jänner|Februar|März|April|Mai|Juni|Juli|August|September|"
          "Oktober|November|Dezember")
# "3. Dezember", "2. Advent", "10. Klasse", "am 5. ist ..." (kleines Wort danach)
ORDINAL_RE = re.compile(
    r"\b(\d{1,4})\.(?=\s+(?:" + MONATE + r"|Advent|Sonntag|Klasse|Jahrgang|Platz|"
    r"Mal|Jahrhundert|Stock|Etage|Geburtstag|Jubiläum|[a-zäöüß]))")


def lade(pfad=LISTE):
    with open(pfad, encoding="utf-8") as fh:
        return json.load(fh)


def codepunkt(spec):
    """'U+200B' -> 0x200B;  'U+E0000-U+E007F' -> (start, ende)."""
    if "-" in spec:
        a, b = spec.split("-")
        return (int(a[2:], 16), int(b[2:], 16))
    return int(spec[2:], 16)


def literal(text):
    """Wörtlicher Suchbegriff, Leerzeichen dürfen auch Zeilenumbrüche sein."""
    return re.escape(text).replace(r"\ ", r"\s+")


def muster_ersetzen(eintrag):
    kern = literal(eintrag["finde"])
    if eintrag.get("stamm"):
        return re.compile(r"\b" + kern + r"(\w*)\b", re.IGNORECASE)
    return re.compile(r"\b" + kern + r"\b", re.IGNORECASE)


def muster_markieren(eintrag):
    return re.compile(r"\b(?:" + eintrag["muster"] + r")\b", re.IGNORECASE)


def muster_streichen(eintrag):
    # Nur ganze Sätze: am Zeilenanfang oder nach Satzzeichen.
    return re.compile(
        r"(?im)(?:^[ \t]*|(?<=[.!?])[ \t]+)(?:" + eintrag["muster"]
        + r")\b[^\n.!?]{0,25}[.!?]*")


def muster_strukturen(liste):
    fertig = []
    for s in liste["strukturen"]:
        try:
            fertig.append((s, re.compile(s["regex"], re.MULTILINE)))
        except re.error:
            continue
    return fertig


def saetze(text):
    """Deutsche Sätze mit mehr als zwei Wörtern."""
    t = text
    for abk in ABKUERZUNGEN:
        t = t.replace(abk, abk.replace(".", "\x01"))
    t = ORDINAL_RE.sub(lambda m: m.group(1) + "\x01", t)
    t = URL_RE.sub("URL", t)
    return [s.strip().replace("\x01", ".") for s in SATZ_RE.findall(t)
            if len(s.split()) > 2]


def woerter(text):
    return WORT_RE.findall(URL_RE.sub(" ", text))


def satzanfang(text, pos):
    """Steht die Stelle am Satzanfang?"""
    davor = text[:pos].rstrip(" \t")
    return davor == "" or davor[-1] in ".!?\n„\""
