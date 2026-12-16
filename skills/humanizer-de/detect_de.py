#!/usr/bin/env python3
"""
detect_de.py - fünf Prüfungen, wie maschinell ein deutscher Text wirkt.

Deutsche Fassung von detect.py aus li-human (Jake Schincariol, MIT).

Was das ist: fünf lokale Faustregeln nach den Signalen, auf die öffentliche
KI-Detektoren achten. Alles läuft auf Deinem Rechner, nichts wird hochgeladen.

Was das nicht ist: GPTZero, Originality, Copyleaks, Winston oder Turnitin.
Es ruft deren Dienste nicht auf und kann deren Urteil nicht vorhersagen.

Jede Prüfung gibt einen MENSCH-Wert von 0 bis 100. Höher ist besser.

Unterschiede zum englischen Original:
  KONKRET   Deutsch schreibt alle Substantive groß, Eigennamen lassen sich so
            nicht erkennen. Gezählt werden Zahlen, Abkürzungen in Versalien
            (SMMP, KI), Monate, Wochentage, Uhrzeiten, Euro und Prozent.
  STIMME    Statt englischer Kurzformen (it's, don't) zählen Abtönungs-
            partikeln und Umgangsformen (mal, halt, eben, doch, gibt's).
            Personalpronomen schließen "Sie/Ihnen" ein.
  SPUREN    Deutsche Anführungszeichen „…“ gelten als korrekt und zählen
            nicht. Gezählt werden unsichtbare Zeichen, Geviertstriche,
            Gedankenstriche im Satz, englische Anführungszeichen,
            Auslassungszeichen und geschützte Leerzeichen.

Aufruf
  python3 detect_de.py entwurf.txt
  python3 detect_de.py vorher.txt nachher.txt
  python3 detect_de.py entwurf.txt --json
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

import gemeinsam as g

ZAHLEN = re.compile(r"(?<![\w-])\d[\d.,]*(?:\s?%|\s?€)?")
VERSALIEN = re.compile(r"\b[A-ZÄÖÜ]{2,}\b")
KALENDER = re.compile(r"\b(?:" + g.MONATE + r"|Montag|Dienstag|Mittwoch|Donnerstag|"
                      r"Freitag|Samstag|Sonnabend|Sonntag|Uhr|Euro|Prozent)\b")
PARTIKELN = re.compile(r"\b(?:mal|halt|eben|doch|schon|eh|ruhig|bloß|übrigens|"
                       r"ehrlich gesagt|naja|tja|okay|ok)\b", re.IGNORECASE)
KURZFORMEN = re.compile(r"\b\w+['’]s\b|\b(?:hab|nich|nen|'n)\b", re.IGNORECASE)
PRONOMEN = re.compile(r"\b(?:ich|mich|mir|mein\w*|wir|uns|unser\w*|du|dich|dir|"
                      r"dein\w*|ihr|euch|euer\w*|eure\w*)\b|\b(?:Sie|Ihnen|Ihre?[mnrs]?)\b",
                      re.IGNORECASE)


def klemmen(n):
    return max(0.0, min(100.0, n))


def skala(wert, mensch, maschine):
    if mensch == maschine:
        return 50.0
    return klemmen((wert - maschine) / (mensch - maschine) * 100)


def pruef_streuung(text):
    laengen = [len(s.split()) for s in g.saetze(text)]
    if len(laengen) < 4:
        return 50.0, "zu kurz zum Urteilen"
    mittel = statistics.mean(laengen)
    cv = statistics.pstdev(laengen) / mittel if mittel else 0
    return skala(cv, 0.70, 0.22), f"Streuung {cv:.2f} über {len(laengen)} Sätze (Ziel 0,55+)"


def pruef_konkret(text):
    w = g.woerter(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Urteilen"
    ohne_url = g.URL_RE.sub(" ", text)
    treffer = (len(ZAHLEN.findall(ohne_url)) + len(set(VERSALIEN.findall(ohne_url)))
               + len(KALENDER.findall(ohne_url)))
    dichte = treffer * 100 / len(w)
    return (skala(dichte, 4.0, 0.5),
            f"{treffer} konkrete Marker, {dichte:.1f} pro 100 Wörter (Ziel 3+)")


def pruef_floskeln(text, liste):
    w = g.woerter(text)
    if not w:
        return 50.0, "leer"
    treffer, gefunden = 0, []
    for e in liste["ersetzen"]:
        n = len(g.muster_ersetzen(e).findall(text))
        if n:
            treffer += n
            gefunden.append(e["finde"])
    for e in liste["saetze_streichen"]:
        n = len(g.muster_streichen(e).findall(text))
        if n:
            treffer += n
            gefunden.append(e["muster"].split("(")[0].strip() + "…")
    for e in liste["markieren"]:
        gef = [m.group(0) for m in g.muster_markieren(e).finditer(text)]
        if gef:
            treffer += len(gef)
            gefunden.append(gef[0])
    dichte = treffer * 100 / len(w)
    detail = f"{treffer} Floskeln, {dichte:.1f} pro 100 Wörter"
    if gefunden:
        detail += " (" + ", ".join(gefunden[:4]) + (", ..." if len(gefunden) > 4 else "") + ")"
    return skala(dichte, 0.0, 4.0), detail


def pruef_spuren(text):
    unsichtbar = sum(1 for c in text if unicodedata.category(c) == "Cf")
    geviert = text.count("—")
    gedanke = len(re.findall(r"[ \t]–[ \t]", text))
    englisch = text.count("”")
    ausl = text.count("…")
    geschuetzt = sum(text.count(c) for c in "   ")
    summe = unsichtbar * 4 + geviert * 2 + gedanke * 2 + englisch + ausl + geschuetzt
    pro1k = summe * 1000 / max(len(text), 1)
    detail = (f"{unsichtbar} unsichtbar, {geviert} Geviertstrich, {gedanke} Gedankenstrich, "
              f"{englisch} engl. Anführung, {ausl} Auslassungszeichen, {geschuetzt} geschützte Leerzeichen")
    return skala(pro1k, 0.0, 12.0), detail


def pruef_stimme(text, liste):
    w = g.woerter(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Urteilen"
    pro100 = 100 / len(w)
    locker = (len(PARTIKELN.findall(text)) + len(KURZFORMEN.findall(text))) * pro100
    person = len(PRONOMEN.findall(text)) * pro100
    muster, namen = 0, []
    for s, m in g.muster_strukturen(liste):
        n = len(m.findall(text))
        if n:
            muster += n
            namen.append(s["id"])
    punkte = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    gleich = len(punkte) >= 3 and statistics.pstdev(punkte) < 1.6
    wert = (skala(locker, 3.0, 0.3) * 0.35
            + skala(person, 8.0, 1.0) * 0.35
            + klemmen(100 - muster * 22) * 0.30)
    if gleich:
        wert -= 12
        namen.append("gleich-lange-Aufzählung")
    detail = (f"{locker:.1f} Partikeln/Kurzformen, {person:.1f} Pronomen pro 100 Wörter, "
              f"{muster} Strukturmuster")
    if namen:
        detail += " [" + ", ".join(namen[:4]) + "]"
    return klemmen(wert), detail


PRUEFUNGEN = ["STREUUNG", "KONKRET", "FLOSKELN", "SPUREN", "STIMME"]


def pruefen(text, liste):
    r = {
        "STREUUNG": pruef_streuung(text),
        "KONKRET": pruef_konkret(text),
        "FLOSKELN": pruef_floskeln(text, liste),
        "SPUREN": pruef_spuren(text),
        "STIMME": pruef_stimme(text, liste),
    }
    werte = [r[p][0] for p in PRUEFUNGEN]
    gesamt = statistics.mean(werte) * 0.6 + min(werte) * 0.4
    urteil = "OK" if gesamt >= 70 and min(werte) >= 55 else (
        "PRÜFEN" if gesamt >= 50 else "AUFFÄLLIG")
    return r, gesamt, urteil


def balken(wert, breite=24):
    voll = round(wert / 100 * breite)
    return "#" * voll + "." * (breite - voll)


def ausgeben(r, gesamt, urteil, titel_zusatz=None, aus=sys.stdout):
    titel = "KI-PRÜFUNG" + (f"  -  {titel_zusatz}" if titel_zusatz else "")
    print("\n" + titel, file=aus)
    print("=" * max(len(titel), 62), file=aus)
    for p in PRUEFUNGEN:
        wert, detail = r[p]
        print(f"  {p:<13} {balken(wert)} {wert:5.1f}", file=aus)
        print(f"  {'':<13} {detail}", file=aus)
    print("-" * 62, file=aus)
    print(f"  {'MENSCH-WERT':<13} {balken(gesamt)} {gesamt:5.1f}   {urteil}", file=aus)
    if urteil != "OK":
        schwach = min(PRUEFUNGEN, key=lambda p: r[p][0])
        print(f"\n  Schwächster Wert: {schwach}. Den zuerst angehen.", file=aus)
    print("", file=aus)


def main():
    ap = argparse.ArgumentParser(description="Prüfen, wie maschinell ein deutscher Text wirkt.")
    ap.add_argument("eingabe", nargs="?", default="-", help="Datei, oder - für stdin")
    ap.add_argument("vergleich", nargs="?", help="zweite Datei für vorher/nachher")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--liste", default=g.LISTE)
    args = ap.parse_args()

    liste = g.lade(args.liste)
    lies = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()
    ziele = [(args.eingabe, lies(args.eingabe))]
    if args.vergleich:
        ziele.append((args.vergleich, lies(args.vergleich)))

    ergebnis = []
    for name, text in ziele:
        r, gesamt, urteil = pruefen(text, liste)
        ergebnis.append((name, r, gesamt, urteil))

    if args.json:
        daten = [{"quelle": n, "pruefungen": {k: {"wert": round(v[0], 1), "detail": v[1]}
                                               for k, v in r.items()},
                  "mensch_wert": round(gs, 1), "urteil": u} for n, r, gs, u in ergebnis]
        print(json.dumps(daten if args.vergleich else daten[0], indent=2, ensure_ascii=False))
        return

    for name, r, gesamt, urteil in ergebnis:
        ausgeben(r, gesamt, urteil, os.path.basename(name) if args.vergleich else None)
    if args.vergleich:
        (_, _, a, ua), (_, _, b, ub) = ergebnis
        print(f"  {a:.1f} {ua}  ->  {b:.1f} {ub}   ({b - a:+.1f})\n")

    sys.exit(0 if ergebnis[-1][3] == "OK" else 1)


if __name__ == "__main__":
    main()
