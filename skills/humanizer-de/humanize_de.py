#!/usr/bin/env python3
"""
humanize_de.py - KI-Spuren aus einem deutschen Text entfernen.

Deutsche Fassung von humanize.py aus li-human (Jake Schincariol, MIT).

Vier Durchgänge, in dieser Reihenfolge:

  1. UNSICHTBAR   Nullbreiten-Zeichen, bedingte Trennstriche, BOM, Tag-Zeichen
                  löschen; geschützte und schmale Leerzeichen zu normalen machen.
  2. TYPOGRAFIE   Geviertstrich und Gedankenstrich (–) im Satz werden Komma.
                  Bis-Strich zwischen Zahlen wird Bindestrich (9-17 Uhr).
                  Deutsche Anführungszeichen „…“ und ‚…‘ bleiben stehen,
                  englische “…” werden zu „…“. Apostroph ’ bleibt.
                  Auslassungszeichen … wird zu drei Punkten.
  3. WORTLISTE    Nur die sicheren Fälle aus floskeln.json werden getauscht
                  (Endungen bleiben: nahtlose -> reibungslose). Bühnensätze
                  wie "Lass das mal sacken." werden als ganzer Satz gelöscht.
  4. MELDEN       Alles, was im Deutschen nur mit Umbau des Satzes geht, wird
                  gemeldet, nicht getauscht: Floskeln, Einstiege, Strukturen
                  wie "Nicht nur X, sondern Y", gleich lange Sätze.

Aufruf
  python3 humanize_de.py entwurf.txt
  python3 humanize_de.py entwurf.txt --bericht
  python3 humanize_de.py entwurf.txt -o sauber.txt --bericht
  pbpaste | python3 humanize_de.py - --bericht
  python3 humanize_de.py entwurf.txt --json
"""

import argparse
import json
import re
import statistics
import sys
import unicodedata

import gemeinsam as g


def urls_schuetzen(text):
    gefunden = []

    def ablegen(m):
        gefunden.append(m.group(0))
        return f"\x00URL{len(gefunden) - 1}\x00"

    return g.URL_RE.sub(ablegen, text), gefunden


def urls_zurueck(text, gefunden):
    for i, url in enumerate(gefunden):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def durchgang_unsichtbar(text, liste):
    treffer = []
    for e in liste["unsichtbar"]:
        cp = g.codepunkt(e["cp"])
        if isinstance(cp, tuple):
            muster = "[" + re.escape(chr(cp[0])) + "-" + re.escape(chr(cp[1])) + "]"
        else:
            muster = re.escape(chr(cp))
        n = len(re.findall(muster, text))
        if n:
            treffer.append({"name": e["cp"] + " " + e["name"], "anzahl": n,
                            "aktion": "gelöscht" if e["aktion"] == "loeschen" else "Leerzeichen"})
            text = re.sub(muster, "" if e["aktion"] == "loeschen" else " ", text)
    rest = [c for c in text if unicodedata.category(c) == "Cf" and c != "\x00"]
    if rest:
        treffer.append({"name": "sonstige unsichtbare Formatzeichen", "anzahl": len(rest),
                        "aktion": "gelöscht"})
        text = "".join(c for c in text if unicodedata.category(c) != "Cf" or c == "\x00")
    return text, treffer


def durchgang_typografie(text):
    treffer = []

    def zaehle(name, n, ziel):
        if n:
            treffer.append({"name": name, "anzahl": n, "ziel": ziel})

    # Geviertstrich: immer Komma.
    n = text.count("—")
    text = re.sub(r"[ \t]*—[ \t]*", ", ", text)
    zaehle("— Geviertstrich", n, "Komma (prüfen, ob ein Punkt besser passt)")

    # Halbgeviertstrich: drei Rollen.
    n_bis = len(re.findall(r"(?<=\d)[ \t]*–[ \t]*(?=\d)", text))
    text = re.sub(r"(?<=\d)[ \t]*–[ \t]*(?=\d)", "-", text)
    n_liste = len(re.findall(r"(?m)^([ \t]*)–[ \t]+", text))
    text = re.sub(r"(?m)^([ \t]*)–[ \t]+", r"\1- ", text)
    n_gedanke = len(re.findall(r"[ \t]+–[ \t]+", text))
    text = re.sub(r"[ \t]+–[ \t]+", ", ", text)
    n_rest = text.count("–")
    text = text.replace("–", "-")
    zaehle("– Bis-Strich zwischen Zahlen", n_bis, "Bindestrich")
    zaehle("– als Aufzählungszeichen", n_liste, "Bindestrich")
    zaehle("– Gedankenstrich im Satz", n_gedanke, "Komma (prüfen, ob ein Punkt besser passt)")
    zaehle("– sonstiger Halbgeviertstrich", n_rest, "Bindestrich")

    # Aufräumen nach eingesetzten Kommas.
    text = re.sub(r",[ \t]*([,.;:!?])", r"\1", text)
    text = re.sub(r",[ \t]*\n", "\n", text)
    text = re.sub(r"(?m)^[ \t]*,[ \t]*", "", text)

    # Englische doppelte Anführungszeichen eindeutschen.
    n = len(re.findall(r"“([^“”„\n]{1,300})”", text))
    text = re.sub(r"“([^“”„\n]{1,300})”", r"„\1“", text)
    zaehle("“…” englische Anführungszeichen", n, "„…“")
    n = len(re.findall(r"„([^“”„\n]{1,300})”", text))
    text = re.sub(r"„([^“”„\n]{1,300})”", r"„\1“", text)
    zaehle("„…” falsches Schlusszeichen", n, "„…“")

    for zeichen, name, ziel in (("…", "… Auslassungszeichen", "..."),
                                ("•", "• Aufzählungspunkt", "-"),
                                ("→", "→ Pfeil", "->")):
        n = text.count(zeichen)
        text = text.replace(zeichen, ziel)
        zaehle(name, n, ziel)
    return text, treffer


def gross_klein(text, pos, quelle, ersatz):
    if not ersatz:
        return ersatz
    if quelle.isupper() and len(quelle) > 1:
        return ersatz.upper()
    if g.satzanfang(text, pos):
        return ersatz[0].upper() + ersatz[1:]
    return ersatz


def durchgang_wortliste(text, liste):
    treffer = []
    eintraege = sorted(liste["ersetzen"], key=lambda e: len(e["finde"]), reverse=True)
    for e in eintraege:
        muster = g.muster_ersetzen(e)
        gef = muster.findall(text)
        if not gef:
            continue
        treffer.append({"finde": e["finde"], "ersatz": e["ersatz"], "anzahl": len(gef),
                        "familie": e["familie"]})

        def tausch(m, e=e, t=text):
            neu = gross_klein(t, m.start(), m.group(0), e["ersatz"])
            return neu + (m.group(1) if e.get("stamm") else "")

        text = muster.sub(tausch, text)

    for e in liste["saetze_streichen"]:
        muster = g.muster_streichen(e)
        gef = muster.findall(text)
        if gef:
            treffer.append({"finde": gef[0].strip(), "ersatz": "(Satz gestrichen)",
                            "anzahl": len(gef), "familie": e["familie"]})
            text = muster.sub("", text)

    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"[ \t]+([,.;:!?])", r"\1", text)
    text = re.sub(r"(?m)^[ \t]+$", "", text)
    text = re.sub(r"(?m)^ (?=\S)", "", text)  # Rest nach gestrichenem Satz am Zeilenanfang
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text, treffer


def floskeln_melden(text, liste):
    meldungen = []
    for e in liste["markieren"]:
        gef = [m.group(0) for m in g.muster_markieren(e).finditer(text)]
        if gef:
            beispiele = sorted(set(x.strip() for x in gef))[:3]
            meldungen.append({"gefunden": beispiele, "anzahl": len(gef),
                              "hinweis": e["hinweis"], "familie": e["familie"]})
    return meldungen


def strukturen_melden(text, liste):
    meldungen = []
    for s, muster in g.muster_strukturen(liste):
        gef = muster.findall(text)
        if gef:
            meldungen.append({"name": s["name"], "anzahl": len(gef), "fix": s["fix"]})
    laengen = [len(s.split()) for s in g.saetze(text)]
    if len(laengen) >= 4:
        mittel = statistics.mean(laengen)
        cv = statistics.pstdev(laengen) / mittel if mittel else 0
        if cv < 0.35:
            meldungen.append({
                "name": f"Gleich lange Sätze (Streuung {cv:.2f})",
                "anzahl": len(laengen),
                "fix": "Einen Satz halbieren, einen anderen laufen lassen. Modelle schreiben gleichmäßig.",
            })
    return meldungen


def humanisieren(text, liste):
    text, urls = urls_schuetzen(text)
    text, unsichtbar = durchgang_unsichtbar(text, liste)
    text, typo = durchgang_typografie(text)
    text, wort = durchgang_wortliste(text, liste)
    text = urls_zurueck(text, urls)
    return text.strip() + "\n", {
        "unsichtbar": unsichtbar,
        "typografie": typo,
        "wortliste": wort,
        "floskeln": floskeln_melden(text, liste),
        "strukturen": strukturen_melden(text, liste),
    }


def bericht_ausgeben(b, aus=sys.stderr):
    def kopf(titel):
        print(f"\n{titel}\n" + "-" * len(titel), file=aus)

    entfernt = sum(h["anzahl"] for k in ("unsichtbar", "typografie", "wortliste") for h in b[k])
    kopf("BERICHT")
    print(f"{entfernt} Stellen automatisch geändert, "
          f"{len(b['floskeln'])} Floskel-Arten und {len(b['strukturen'])} Strukturmuster "
          f"zum Umschreiben gemeldet", file=aus)
    if b["unsichtbar"]:
        kopf("1. UNSICHTBARE ZEICHEN")
        for h in b["unsichtbar"]:
            print(f"  {h['anzahl']:>3}x  {h['name']}  -> {h['aktion']}", file=aus)
    if b["typografie"]:
        kopf("2. TYPOGRAFIE")
        for h in b["typografie"]:
            print(f"  {h['anzahl']:>3}x  {h['name']}  -> {h['ziel']}", file=aus)
    if b["wortliste"]:
        kopf("3. GETAUSCHT")
        for h in b["wortliste"]:
            print(f"  {h['anzahl']:>3}x  {h['finde']}  -> {h['ersatz']}   [{h['familie']}]", file=aus)
    if b["floskeln"]:
        kopf("4. FLOSKELN  (nicht getauscht, selbst umschreiben)")
        for h in b["floskeln"]:
            print(f"  {h['anzahl']:>3}x  {', '.join(h['gefunden'])}   [{h['familie']}]\n"
                  f"        {h['hinweis']}", file=aus)
    if b["strukturen"]:
        kopf("5. STRUKTURMUSTER  (nicht getauscht, selbst umschreiben)")
        for h in b["strukturen"]:
            print(f"  {h['anzahl']:>3}x  {h['name']}\n        {h['fix']}", file=aus)
    if not any(b.values()):
        kopf("SAUBER")
        print("  Nichts gefunden.", file=aus)
    print("", file=aus)


def main():
    ap = argparse.ArgumentParser(description="KI-Spuren aus einem deutschen Text entfernen.")
    ap.add_argument("eingabe", nargs="?", default="-", help="Datei, oder - für stdin")
    ap.add_argument("-o", "--aus", help="bereinigten Text hierhin schreiben statt auf stdout")
    ap.add_argument("--bericht", action="store_true", help="Änderungen auf stderr zeigen")
    ap.add_argument("--json", action="store_true", help="{text, bericht} als JSON ausgeben")
    ap.add_argument("--liste", default=g.LISTE, help="Pfad zu floskeln.json")
    args = ap.parse_args()

    roh = sys.stdin.read() if args.eingabe == "-" else open(args.eingabe, encoding="utf-8").read()
    liste = g.lade(args.liste)
    sauber, bericht = humanisieren(roh, liste)

    if args.json:
        print(json.dumps({"text": sauber, "bericht": bericht}, indent=2, ensure_ascii=False))
        return
    if args.aus:
        with open(args.aus, "w", encoding="utf-8") as fh:
            fh.write(sauber)
        print(f"geschrieben: {args.aus}", file=sys.stderr)
    else:
        sys.stdout.write(sauber)
    if args.bericht:
        bericht_ausgeben(bericht)


if __name__ == "__main__":
    main()
