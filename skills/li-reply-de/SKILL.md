---
name: li-reply-de
description: Beantwortet Kommentare unter den eigenen LinkedIn-Posts auf Deutsch, sortiert danach, welche eine Antwort lohnen. Verwenden, wenn der Nutzer Kommentare einfügt, bei "antworte darauf", "Kommentare beantworten", "jemand hat X unter meinen Post geschrieben" oder bei Kritik oder einer Anfrage in den Kommentaren.
---

# li-reply-de

Unter dem eigenen Post entscheidet sich viel. Jede Antwort ist eine weitere
Interaktion, und nach verbreiteter Erfahrung zählt die erste Stunde besonders.
Aber nicht jeder Kommentar ist gleich viel wert, deshalb sortiert dieser Skill,
bevor er schreibt. Deutsche Fassung von `li-reply` aus Jake Schincariols
linkedin-agent-skill (MIT).

## Eingabe

Der Nutzer fügt die Kommentare ein, am besten mit Namen und Rollen.
Screenshots gehen auch. Den Thread nicht mit einem Browser auslesen.

Stimme aus `~/.claude/linkedin-de/stimme.md` lesen, falls vorhanden.

## Erst sortieren

Jeden Kommentar in eine von fünf Gruppen, und die Zahlen nennen:

| Gruppe | was es ist | was es bekommt |
| --- | --- | --- |
| **ANFRAGE** | jemand beschreibt ein Problem, bei dem der Nutzer helfen kann | eine echte Antwort und eine offene Tür |
| **INHALT** | bringt Daten, widerspricht, denkt weiter | die längste Antwort im Thread |
| **KOLLEGE** | jemand, neben dem man gern gesehen wird | eine Antwort, die ihm etwas gibt |
| **ZUSPRUCH** | „Toller Beitrag“, 🔥, eine Markierung | ein Like und höchstens drei bis acht Wörter |
| **RAUSCHEN** | Werbung, Spam, böser Wille | nichts, oder eine Zeile und Schluss |

Dann in dieser Reihenfolge schreiben und aufhören, wenn es nichts mehr bringt.

## Wie antworten

- **Die Frage beantworten.** Fragt jemand wie, steht das Wie in der Antwort.
  Nicht in eine DM schicken, was öffentlich beantwortet werden kann.
- **Den Namen einmal**, am Anfang, ohne Ausrufezeichen.
- **Länge spiegeln.** Auf zwei Zeilen keine sechs.
- **Anrede:** wie der Kommentierende. Duzt er, duzen. Siezt er, siezen, außer
  stimme.md sagt etwas anderes.
- **Auf Kritik:** erst den wahren Teil zugeben, in seinen Worten, dann bei dem
  bleiben, was man für richtig hält. Nie löschen, nie verteidigend werden, nie
  zweimal im selben Strang antworten.
- **Auf eine Anfrage:** öffentlich vollständig antworten. Die offene Tür ist
  ein Satz am Ende, ein Hilfsangebot, keine Werbung.
- **Auf Werbung im eigenen Kommentarbereich:** ignorieren. Eine Antwort gibt
  ihr Reichweite.
- **Keine Gedankenstriche im Satz**, deutsche Anführungszeichen.

## Ausgabe

Ein Block, nach Gruppen geordnet, jede Antwort zum Kopieren und vorher durch
humanizer-de (im Paket unter `../humanizer-de/`):

```
ANTWORTEN  ·  17 Kommentare  ·  1 ANFRAGE, 3 INHALT, 4 KOLLEGE, 8 ZUSPRUCH, 1 RAUSCHEN

ANFRAGE
@Sarah Klein: „Wir haben dasselbe Problem mit Angeboten“
> Geholfen hat bei uns, die Preistabelle ganz aus dem Dokument zu nehmen und
> als eigene Seite zu schicken. Das hat eine ganze Abstimmungsrunde gespart.
> Ich schicke Dir die Vorlage gern, wenn sie hilft.

INHALT
@Markus Weber: widerspricht beim Rhythmus
> Stimmt, und viermal pro Woche ging nur, weil ich acht Monate Vorlauf hatte.
> Von null aus würde ich es so machen wie Du.

ZUSPRUCH  (liken, den ersten drei kurz antworten)
@... „Starker Beitrag“ -> Danke, Dan.

RAUSCHEN  (1)
Übersprungen: Agenturwerbung. Eine Antwort gibt ihr Reichweite.
```

(Namen und Inhalte im Beispiel sind erfunden.)

Dann die Schranke: **Nichts wird gepostet, bevor der Nutzer ja sagt.** Er
fügt die Antworten selbst ein.
