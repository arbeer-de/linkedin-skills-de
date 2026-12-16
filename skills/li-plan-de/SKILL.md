---
name: li-plan-de
description: Plant die LinkedIn-Woche auf Deutsch, was gepostet wird, wann, und mit wem man sich austauscht. Verwenden bei "plan meine Woche", "was soll ich posten", "Redaktionsplan LinkedIn", "mir fällt nichts ein" oder für einen Postingplan mit Liste zum Kommentieren.
---

# li-plan-de

Die Schaltzentrale. Die anderen Skills führen aus, dieser entscheidet, was
ausgeführt wird. Einmal pro Woche, immer am selben Tag. Deutsche Fassung von
`li-plan` aus Jake Schincariols linkedin-agent-skill (MIT).

## Eingabe

`~/.claude/linkedin-de/stimme.md` und `log.md` lesen, falls vorhanden. Der
Plan soll kein Thema der letzten zwei Wochen wiederholen. Fehlen sie, nach
vier Dingen fragen und sie festhalten:

1. Was der Nutzer anbietet oder vertritt, und für wen.
2. Die drei oder vier Themen, für die er bekannt sein will.
3. Was diese Woche wirklich passiert ist: ein Gespräch, eine Zahl, ein Fehler,
   etwas Gebautes, ein Streit. Daraus entstehen Posts.
4. Zehn bis zwanzig Menschen oder Organisationen, bei denen er sichtbar sein
   will.

## Was gepostet wird

Vier Posts pro Woche schlagen sieben. Regelmäßigkeit ist ein Boden, kein Ziel,
und der fünfte Post einer Woche ist fast immer der schwache. Wer weniger
postet, plant weniger Plätze, nicht dünnere Posts.

Über die Woche mischen, nie zweimal dieselbe Art hintereinander:

| Art | Anteil | Aufgabe |
| --- | --- | --- |
| **Beleg** | 1 pro Woche | etwas, das passiert ist, mit Zahl |
| **Meinung** | 1 pro Woche | eine Haltung, die Follower kosten kann |
| **Anleitung** | 1 pro Woche | eine Sache, die der Leser heute tun kann |
| **Geschichte** | 1 alle zwei Wochen | eine Szene mit wörtlicher Rede und einem Preis |
| **Angebot** | 1 alle zwei Wochen | was man anbietet, klar gesagt, ohne Entschuldigung |

Für jeden Platz: Thema, der konkrete Dreh aus dem, was diese Woche wirklich
passiert ist, und die Nummer der passenden Einstiegsformel aus
`../li-post-de/einstiege.json`. Kein Thema, sondern ein Dreh. „KI“ ist kein
Plan. „Das Angebot, das wir verloren haben, weil im KI-Entwurf ein
Gedankenstrich stand“ ist ein Post.

## Wann gepostet wird

Posten, wenn das Publikum am Schreibtisch sitzt. Für ein berufliches Publikum
in einer Zeitzone gilt als Erfahrungswert Dienstag bis Donnerstag, 7:30 bis
9:30 Uhr Ortszeit, danach Montagnachmittag und Freitagvormittag. Am Wochenende
persönliche Geschichten oder nichts. Das sind Faustregeln des Originalautors,
keine Zahlen von LinkedIn.

Und deutlich sagen: **Tag und Uhrzeit zählen viel weniger als die erste
Zeile.** Wer Uhrzeiten optimiert, bevor die Einstiege tragen, poliert das
Falsche.

Uhrzeiten nach der Zeitzone des Publikums, nicht des Nutzers, falls die
abweichen.

## Mit wem man sich austauscht

Eine Liste mit zehn Namen, dreigeteilt:

- **5 Reichweite:** Menschen mit einem Publikum, das der Nutzer erreichen will,
  und zu deren Posts er wirklich etwas beitragen kann. Früh kommentieren, bevor
  der Post viele Kommentare hat.
- **3 Kollegen:** gleiche Ebene, gleiches Feld. Die Gruppe, die zurück
  kommentiert.
- **2 Entscheider:** Menschen, die wirklich etwas brauchen könnten, was der
  Nutzer anbietet. Wochenlang kommentieren, bevor es eine DM gibt, und nie im
  Kommentar werben.

Wer nichts verkauft (etwa Kommunikation einer Einrichtung), ersetzt
„Entscheider“ durch die Menschen, die er erreichen will: Bewerber,
Kooperationspartner, Presse.

Täglich etwa 20 Minuten, vor dem eigenen Post, nicht danach.

## Ausgabe

```
WOCHE AB 8. SEPTEMBER

MO  nur kommentieren  (20 Min., Liste unten)
DI  8:15  BELEG       #17 Zeitanker    das Angebot von fünf Stunden auf 20 Minuten
MI  nur kommentieren
DO  8:00  MEINUNG     #1  Gegenthese   warum wir Erstgespräche abgeschafft haben
FR  8:30  ANLEITUNG   #21 Geschenkt    die Vier-Zeilen-Mail, komplett im Post
SA  -
SO  16:00 GESCHICHTE  #9  Szene        die Mail „Wir nehmen jemand Günstigeren“

AUSTAUSCH  (5 Reichweite / 3 Kollegen / 2 Entscheider)
  ...

Sag „schreib Dienstag“, dann entwerfe ich ihn.
```

(Beispielinhalte erfunden. Im echten Plan nur, was der Nutzer genannt hat.)

Den Plan nach `~/.claude/linkedin-de/plan.md` schreiben, damit die anderen
Skills ihn lesen können. Nichts wird geplant oder gepostet. Das ist ein Plan,
der Nutzer setzt ihn um.
