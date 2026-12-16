---
name: li-post-de
description: Schreibt aus einer Idee einen deutschen LinkedIn-Post mit 21 Einstiegsformeln, in der Stimme des Nutzers und durch humanizer-de bereinigt. Verwenden bei "schreib einen LinkedIn-Post", "mach daraus einen Post", "Einstieg für LinkedIn", "Post über X". Liefert drei Einstiege, einen Entwurf und einen Block zum Kopieren, veröffentlicht nie selbst.
---

# li-post-de

Macht aus einer rohen Idee einen LinkedIn-Post, der nach dem Menschen klingt,
der ihn postet. Deutsche Fassung von `li-post` aus Jake Schincariols
linkedin-agent-skill (MIT).

## Bevor Du schreibst

1. **Stimme lesen.** `~/.claude/linkedin-de/stimme.md`, falls vorhanden. Gibt
   es sie nicht (etwa im Claude-Chat ohne Dateizugriff), nach **drei eigenen
   Posts** fragen, die Stimme daraus ableiten und als stimme.md anbieten.
   Keine Stimme erfinden. Ein Post in der falschen Stimme ist schlechter als
   keiner.
2. **`einstiege.json` lesen.** 21 Formeln mit Vorlage, Beispiel, Zweck und
   typischer Falle. Die Beispiele sind erfunden und nur Muster.
3. **Dünne Idee nicht aufpolstern.** Bei „Post über KI“ eine gebündelte
   Rückfrage: Was ist passiert, wem, und was hat es gekostet oder gebracht?
   Ein Post braucht eine konkrete, wahre Sache.

## Anrede und Sprache

- Du-Form, außer stimme.md sagt Sie.
- Deutsche Anführungszeichen „…“.
- Keine Gedankenstriche im Satz (– oder —). Punkt oder Komma. Bindestrich ist
  erlaubt.
- Keine wörtlich übersetzten US-Floskeln („Klau es dir“ für „Steal it“). Die
  Formeln sind Muster, der Ton kommt aus stimme.md.

## Die Form

```
Zeile 1   der Einstieg. Allein. Er muss die Kürzung vor „mehr anzeigen“
          überleben, auf dem Handy grob nach 140 Zeichen.
Zeile 2   die Einlösung von Zeile 1, kein Anlauf für Zeile 3.
Hauptteil kurze Absätze, ein bis drei Zeilen, Leerzeile dazwischen.
Wendung   eine Zeile, die das Vorherige neu einordnet.
Schluss   eine konkrete Frage oder eine Aufforderung. Nie beides.
```

Länge: 900 bis 1.300 Zeichen als Arbeitsbereich. Unter 400 ist ein Gedanke,
kein Post. Über 2.000 muss sich jede Zeile verdienen. LinkedIn erlaubt bis zu
3.000 Zeichen pro Post (Stand Dezember 2026, vor Gebrauch prüfen).

## Ablauf

**1. Drei Einstiege, nicht einer.** Die Idee gegen `einstiege.json` halten und
die drei Formeln wählen, die wirklich passen. Verschiedene Formeln, nicht drei
Varianten derselben. Als nummerierte Zeilen zeigen und in einem Satz sagen,
welchen Du nehmen würdest und warum.

**2. Den Post ausschreiben**, auf dem stärksten Einstieg.

**3. Bereinigen.** Den Entwurf durch humanizer-de schicken, bevor der Nutzer
ihn sieht: `humanize_de.py` und `detect_de.py` im Skill humanizer-de (im
Paket unter `../humanizer-de/`). Gemeldete Floskeln und Strukturmuster selbst
umschreiben. Ist humanizer-de nicht installiert, die Regeln aus seiner
SKILL.md von Hand anwenden und das sagen.

**4. Block ausgeben.** Zum Kopieren, in einem Codeblock, genau so, wie er
eingefügt werden soll. Darunter:

```
POST FERTIG
Einstieg:   #17 Zeitanker
Länge:      1.140 Zeichen
Prüfung:    6 Stellen bereinigt, Mensch-Wert 84 OK
Termin:     Dienstag 8:15 Uhr (aus Deinem Plan)

Antworte „ja“, dann trage ich ihn ins Log ein, oder sag, was sich ändern soll.
```

**5. Nie veröffentlichen.** Dieser Skill liefert Text. Der Nutzer postet. Bei
„ja“ den Post mit Datum, Einstieg und erster Zeile an
`~/.claude/linkedin-de/log.md` anhängen, damit `li-audit-de` später eine
Geschichte hat.

## Regeln, die den Unterschied machen

- **Ein Gedanke pro Post.** Hat der Entwurf zwei, sind es zwei Posts. Sagen.
- **Zahlen statt Adjektive.** „4.200 Euro“ schlägt „viel“. Fehlt eine Zahl,
  danach fragen, statt um das Loch herumzuschreiben.
- **Keine Mitmach-Köder.** „Was meint ihr?“ und „Seht ihr das auch so?“ sind
  tot. Die Schlussfrage muss eine sein, die nur dieser Post stellen kann.
- **Kein „Kommentiere STICHWORT“.** Wer etwas verschenkt, gibt es direkt.
- **Höchstens drei Hashtags**, am Ende, und nur echte Themen.
- **Links:** Verbreiteter Erfahrungswert, von LinkedIn nicht bestätigt: Posts
  mit externem Link laufen schwächer. Deshalb den Link oft in den ersten
  Kommentar und das im Block vermerken. Dem Nutzer die Entscheidung lassen.
- **Nichts erfinden.** Keine Zahlen, Kunden, Umsätze, Ergebnisse oder Zitate
  unter dem Namen des Nutzers, auch nicht als Platzhalter-Beispiel. Fehlt eine
  Zahl, steht `{{Deine Zahl}}` im Entwurf, mit Hinweis.

## Beispiel

```
li-post-de: Wir haben ein internes Werkzeug gebaut, Angebote dauern jetzt 20 Minuten statt fünf Stunden
```

```
EINSTIEGE
1. #17 Zeitanker   Ein Angebot zu schreiben hat mich früher fünf Stunden gekostet. Heute 20 Minuten.
2. #12 Vergleich   Ein Angebotsschreiber für 12.000 Euro gegen ein Wochenende und eine Vorlage. Das Wochenende hat gewonnen.
3. #3  Fehler      Zwei Jahre lang habe ich Kunden Stunden berechnet, die ich mit Formatieren verschwendet habe.

Ich nehme #17: Das Verhältnis ist glaubwürdig, und die Zahl ist Deine.
```

(Die Zahlen in #12 stammen nicht vom Nutzer. In einem echten Durchgang stünde
dort `{{Deine Zahl}}`.)
