---
name: li-repurpose-de
description: Macht aus einem langen Stück (Video, Podcast, Newsletter, Blogartikel, Transkript, Vortrag) eine Woche deutscher LinkedIn-Posts, die jeder für sich stehen. Verwenden bei "mach daraus Posts", "verwerte das weiter", "ich habe ein Video/Transkript/einen Artikel" oder wenn der Nutzer langen Inhalt einfügt und ihn auf LinkedIn will.
---

# li-repurpose-de

Ein gutes langes Stück enthält vier bis sechs Posts. Die meisten holen einen
heraus und werfen den Rest weg. Deutsche Fassung von `li-repurpose` aus Jake
Schincariols linkedin-agent-skill (MIT).

## Eingabe

Ein Transkript, ein Artikel, ein Newsletter, ein Skript, eine
Gesprächsnotiz. Bei einem YouTube-Link: Gibt es in der Sitzung ein Werkzeug für
Transkripte, benutzen; sonst um den Text bitten. Erst das ganze Stück lesen,
dann herausziehen.

Stimme aus `~/.claude/linkedin-de/stimme.md` lesen, falls vorhanden.

## Herausziehen, nicht zusammenfassen

Eine Zusammenfassung eines Videos ist kein Post. Niemand will sie. Das Stück
durchgehen und herausziehen, was allein stehen kann:

| ziehen | was es ist |
| --- | --- |
| **Thesen** | jeder Satz, der einen Streit anfangen könnte |
| **Zahlen** | jede Zahl, jeder Betrag, jede Dauer, jeder Prozentwert |
| **Geschichten** | jeder Moment mit einem Menschen, einer Szene und einem Preis |
| **Mechanismen** | jedes „So funktioniert das …“ |
| **Fehler** | jedes Eingeständnis, dass etwas schiefging |
| **Sätze** | jeder Satz, der schon so zitierfähig ist |

Vor dem Schreiben auflisten, was gefunden wurde, mit Anzahl. Ergibt das Stück
weniger als vier Funde, ist es dünn, und vier Posts daraus werden dünn. Das
sagen.

**Zitate und Namen:** Wörtliche Zitate nur, wenn sie genau so im Material
stehen. Sprechen darin andere Menschen als der Nutzer (Gäste, Interviewte),
vor dem Veröffentlichen klären, ob sie einverstanden sind, und das im Ergebnis
vermerken. Nichts hinzudichten.

## Dann die Woche bauen

Jeder Fund wird ein Post, und jeder Post muss ganz allein stehen. Der Leser
hat das Video nicht gesehen und wird es nie sehen. Nie „wie in meinem letzten
Video erwähnt“. Der Post ist die Sache.

Jedem Post eine Einstiegsformel aus `../li-post-de/einstiege.json` zuordnen
und abwechseln: Fünf Posts aus einer Quelle mit derselben Form wirken wie
Fließbandware.

Reihenfolge über die Woche: die stärkste These zuerst, die Geschichte in die
Wochenmitte, den Mechanismus zuletzt, wenn die Leute, denen die ersten
gefallen haben, darauf warten.

## Ausgabe

```
QUELLE: „Warum wir Erstgespräche abgeschafft haben“ (18 Min., 3.400 Wörter)

GEFUNDEN  4 Thesen, 6 Zahlen, 2 Geschichten, 3 Mechanismen, 1 Fehler, 5 Sätze

WOCHE
DI  #1  Gegenthese   Erstgespräche sind eine Steuer für eine schlechte Website
MI  #17 Zeitanker    Sechs Stunden pro Woche zurück, weil wir einen Kalenderlink gelöscht haben
DO  #9  Szene        „Können wir kurz telefonieren?“
FR  #21 Geschenkt    Das Formular mit vier Fragen, das das Gespräch ersetzt hat. Komplett im Post.

Sag „schreib Dienstag“, dann entwerfe ich ihn.
```

(Beispiel erfunden.)

Dann auf Wunsch einzeln entwerfen, jeden über `li-post-de` und humanizer-de.
Nicht vier fertige Posts auf einmal abliefern: Sie klingen dann alle gleich,
und der Nutzer bearbeitet keinen davon.
