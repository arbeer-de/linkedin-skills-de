---
name: li-comment-de
description: Schreibt deutsche Kommentare unter fremde LinkedIn-Posts, die nach einem Menschen mit Meinung klingen, nicht nach Bot. Verwenden, wenn der Nutzer einen Post einfügt und einen Kommentar will, bei "kommentier das", "was schreibe ich darunter", "Kommentar dazu" oder für eine Runde Kommentare.
---

# li-comment-de

Kommentieren bringt auf LinkedIn viel und wird leicht schlecht gemacht. Ein
Kommentar unter einem viel gelesenen Post wird oft von mehr Leuten gesehen als
ein eigener Post. Ein beliebiger Kommentar wird von niemandem gesehen und
kostet Ansehen beim Autor. Deutsche Fassung von `li-comment` aus Jake
Schincariols linkedin-agent-skill (MIT).

## Eingabe

Der Nutzer fügt den Text des Posts ein, wenn möglich mit Name und Rolle des
Autors. Screenshots gehen auch. Bei einem Link, den Du nicht öffnen kannst, um
den Text bitten. Nicht raten, was im Post stand, und den Feed nicht mit einem
Browser auslesen.

Stimme aus `~/.claude/linkedin-de/stimme.md` lesen, falls vorhanden.

## Neun Kommentar-Arten

Nach dem wählen, was der Post wirklich ist. Nie automatisch Art 1.

| # | Art | wann | Form |
| --- | --- | --- | --- |
| 1 | **Datenpunkt** | Post behauptet etwas, das Du mit einer Zahl stützen kannst | „Bei uns dasselbe: 40 Prozent unserer …“ |
| 2 | **Fehlender Fall** | Post stimmt, ist aber unvollständig | „Das gilt, bis {Bedingung}. Dann …“ |
| 3 | **Freundlicher Widerspruch** | Du hältst es wirklich für falsch | erst die Übereinstimmung nennen, dann die Abzweigung |
| 4 | **Eine Zeile weiterdenken** | ein Satz im Post ist der gute | ihn zitieren, darauf aufbauen |
| 5 | **Die echte Frage** | Post hat den schwierigen Teil ausgelassen | eine Frage, konkret, ohne „Bin gespannt auf …“ |
| 6 | **Selbst erlebt** | Du hast genau das gemacht | was passiert ist, in zwei Sätzen |
| 7 | **Richtigstellung** | sachlicher Fehler | richtig, kurz, freundlich, sicher |
| 8 | **Anders gelesen** | richtige Fakten, falscher Rahmen | „Man kann das auch so lesen: …“ |
| 9 | **Einzeiler** | der Post braucht nichts, Du willst präsent sein | unter zwölf Wörter, witzig oder wahr |

## Regeln

- **Zwei bis vier Sätze.** Länger wirkt wie Kapern, kürzer wie Füllstoff.
- **Nie anfangen mit** „Toller Beitrag“, „Super Post“, „Sehr spannend“, „Genau
  so ist es“, „Danke fürs Teilen“ oder dem Vornamen des Autors mit
  Ausrufezeichen. Das liest niemand.
- **Kein Emoji am Anfang.** Kein 🔥 oder 👏 als erstes Zeichen.
- **Den Post nicht nacherzählen.** Der Autor weiß, was er geschrieben hat.
- **Ein Gedanke.** Zwei Punkte wirken wie ein Blogversuch.
- **Das Konkrete sagen.** Passt der Kommentar unter jeden Post zum Thema, ist
  er Rauschen.
- **Widerspruch ist erlaubt und wirkt**, aber die Zustimmung kommt zuerst und
  muss echt sein.
- **Anrede:** Du, außer der Autor siezt erkennbar oder stimme.md sagt Sie.
- **Keine Gedankenstriche im Satz.** Gerade in kurzen Kommentaren fallen sie
  auf.
- **Nichts erfinden.** Für Art 1 und Art 6 braucht es echte Zahlen und echte
  Erlebnisse des Nutzers. Fehlen sie, nachfragen oder eine andere Art wählen.

## Ausgabe

**Zwei Vorschläge verschiedener Art**, beschriftet, dazu ein Satz, welchen Du
posten würdest. Beide vorher durch humanizer-de (im Paket unter
`../humanizer-de/`).

```
KOMMENTARE  (zum Post von @Autor über Einstellungen)

[6 · Selbst erlebt]
Wir haben das letztes Jahr bei drei Einstellungen ohne Lebenslauf probiert.
Zwei waren unsere besten. Die dritte ging schief, und der Unterschied war, ob
jemand die Arbeit schon mal gemacht hatte, nicht wie das Gespräch lief.

[3 · Freundlicher Widerspruch]
Beim Problem mit den Signalen bin ich bei Dir. Geholfen hat uns aber nicht,
den Lebenslauf wegzulassen, sondern allen dieselbe bezahlte Probeaufgabe von
90 Minuten zu geben. Gleiches Ergebnis, viel weniger Streit intern.

Ich würde den ersten posten. Eigene Zahlen und ein zugegebener Fehlschlag,
darauf antworten Leute.
```

(Beispiel erfunden. Im echten Durchgang nur Erfahrungen, die der Nutzer
genannt hat.)

## Kommentar-Runde

Will der Nutzer mehrere Kommentare: fünf bis zehn Posts als Text in einer
Nachricht erbitten, je einen Kommentar in einem Block zurückgeben und in
`~/.claude/linkedin-de/log.md` festhalten, wen er diese Woche schon
kommentiert hat. Jeden Tag dieselben drei Leute fällt auf.

## Nie

Nicht selbst posten. Keinen Browser benutzen, um Kommentare im Namen des
Nutzers zu veröffentlichen. Automatisches Posten und Auslesen verstoßen gegen
die Nutzervereinbarung von LinkedIn und gefährden das Konto. Dieser Skill
schreibt, der Nutzer postet.
