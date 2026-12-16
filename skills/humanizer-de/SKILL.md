---
name: humanizer-de
description: Entfernt KI-Spuren aus deutschen Texten (unsichtbare Zeichen, Gedankenstriche, englische Anführungszeichen, KI-Floskeln) und prüft den Entwurf mit fünf lokalen Tests. Verwenden bei "klingt das nach KI?", "entschlacken", "humanisieren", "Gedankenstriche raus" oder vor einem LinkedIn-, Instagram- oder Blogpost auf Deutsch.
---

# humanizer-de

Deutsche Fassung von `li-human` aus Jake Schincariols
[linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill)
(MIT-Lizenz, siehe LICENSE im Repository linkedin-skills-de). Zwei Skripte,
die wirklich laufen. Die anderen Skills im Paket schicken ihre Entwürfe
hierher. Benutzen,
nicht nach Augenmaß urteilen.

```bash
python3 humanize_de.py entwurf.txt -o sauber.txt --bericht   # bereinigen, Änderungen zeigen
python3 detect_de.py entwurf.txt                              # fünf Prüfungen
python3 detect_de.py entwurf.txt sauber.txt                   # vorher/nachher
```

Beide lesen `floskeln.json`. Die Liste ist eine eigene Zusammenstellung, keine
Studie, und soll bearbeitet werden. Wenn der Nutzer ein Wort bewusst verwendet,
das die Liste meldet, Eintrag aus der Datei nehmen.

## Was automatisch geändert wird

1. **Unsichtbare Zeichen.** Nullbreiten-Zeichen, Word Joiner, bedingte
   Trennstriche, BOM, Tag-Zeichen werden gelöscht. Geschützte, schmale und
   andere Sonder-Leerzeichen werden zu normalen Leerzeichen.
2. **Typografie.**
   - Geviertstrich (—) wird Komma.
   - Halbgeviertstrich (–) im Satz wird Komma, zwischen Zahlen Bindestrich
     (9-17 Uhr), am Zeilenanfang Aufzählungs-Bindestrich.
   - Bei jedem eingesetzten Komma prüfen, ob ein Punkt besser passt, und den
     Satz dann selbst teilen.
   - Deutsche Anführungszeichen „…“ und ‚…‘ bleiben stehen. Englische “…” und
     das falsche Schlusszeichen in „…” werden zu „…“. Der Apostroph ’ bleibt.
   - … wird zu drei Punkten, • zu Bindestrich, → zu ->.
3. **Sichere Wörter.** Nur Tausche, die im Deutschen den Satz nicht
   beschädigen: darüber hinaus/des Weiteren -> außerdem, nahtlos ->
   reibungslos (Endung bleibt: nahtlose -> reibungslose), letztendlich ->
   letztlich, unterstreicht -> zeigt und einige mehr. Bühnensätze wie
   „Lass das mal sacken.“ werden als ganzer Satz gestrichen.
4. **URLs** bleiben unangetastet.

## Was nur gemeldet wird

Im Deutschen zerstört ein mechanischer Tausch schnell Wortstellung oder Kasus.
Wer „In der heutigen schnelllebigen Welt“ vorn streicht, hat danach das Verb am
Satzanfang. Deshalb werden diese Fälle **gemeldet, nicht getauscht**:

- Floskeln und Einstiege: „In der heutigen schnelllebigen Welt“, „Es ist
  wichtig zu beachten, dass“, „spielt eine zentrale Rolle“, „Mehrwert“,
  „ganzheitlich“, „auf das nächste Level“, „Wir freuen uns, Ihnen mitteilen zu
  können“ und weitere
- Strukturmuster: „Nicht nur X, sondern Y“, „Es geht nicht um X, es geht um Y“,
  rhetorische Ein-Wort-Fragen als eigene Zeile, inszenierte Enthüllungen
  („Das Ergebnis:“), Dreierreihen, Emoji-Raketen, Hashtag-Wände, reflexhafte
  Mitmach-Fragen, „Kommentiere STICHWORT“-Köder
- Gleich lange Sätze und gleich lange Aufzählungspunkte

Diese Stellen selbst umschreiben, Sinn behalten, dann `detect_de.py` erneut
laufen lassen. Das bringt den Text von PRÜFEN zu OK, und das kann kein Skript.

## Die fünf Prüfungen

`detect_de.py` vergibt je 0 bis 100 Punkte, höher heißt menschlicher.

| Prüfung | misst | maschinell wirkt |
| --- | --- | --- |
| STREUUNG | Schwankung der Satzlängen | alle Sätze gleich lang |
| KONKRET | Zahlen, Versalien-Kürzel (SMMP), Monate, Wochentage, Uhr, Euro, Prozent pro 100 Wörter | abstrakt, keine Zahlen |
| FLOSKELN | Treffer aus der Liste pro 100 Wörter | Standardvokabular |
| SPUREN | unsichtbare Zeichen, Geviert- und Gedankenstriche, englische Anführungszeichen, Auslassungszeichen, geschützte Leerzeichen pro 1.000 Zeichen | typografisch zu glatt |
| STIMME | Abtönungspartikeln und Umgangsformen (mal, halt, doch, gibt's), Personalpronomen, Strukturmuster | keine Partikeln, inszenierte Pointen |

Gesamtwert: 60 % Mittelwert, 40 % schwächste Einzelprüfung, weil ein Detektor
nur ein Signal braucht. OK heißt 70+ und keine Prüfung unter 55.

Grenzen der deutschen Fassung: Eigennamen lassen sich im Deutschen nicht an der
Großschreibung erkennen, KONKRET zählt deshalb weniger als das englische
Original. Texte in der Sie-Form bekommen bei STIMME etwas weniger Punkte, weil
Partikeln dort seltener sind. Sehr kurze Texte (unter 25 Wörtern oder unter
vier Sätzen) bekommen 50 Punkte, weil sich nichts sagen lässt.

## Ehrlich bleiben

Das sind fünf lokale Faustregeln nach den Signalen, auf die öffentliche
Detektoren achten. Sie laufen auf dem eigenen Rechner, nichts wird hochgeladen.
Sie sind **nicht** GPTZero, Originality, Copyleaks, Winston oder Turnitin,
rufen deren Dienste nicht auf und können deren Urteil nicht versprechen. Dem
Nutzer nie sagen, ein Text sei „unentdeckbar“.

## Reihenfolge

1. `humanize_de.py entwurf.txt -o sauber.txt --bericht`
2. Gemeldete Floskeln und Strukturmuster selbst umschreiben. Keine Zahlen,
   Namen oder Zitate erfinden, um KONKRET zu heben. Fehlt eine Zahl, mit
   `{{Zahl}}` markieren und nachfragen.
3. `detect_de.py entwurf.txt sauber.txt` für vorher/nachher.
4. Nicht OK? Den schwächsten Wert angehen und noch einmal. Zwei Runden sind
   normal. Bei fünf Runden war der Entwurf nach Schema geschrieben, dann hilft
   ein neuer Entwurf, nicht noch ein Durchgang.
5. Dem Nutzer den bereinigten Text und den Wert zeigen, nie nur den Wert.
