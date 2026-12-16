---
name: li-carousel-de
description: Baut einen deutschen LinkedIn-Dokument-Post (Karussell), Folientexte, Titelfolie und das PDF zum Hochladen. Verwenden bei "Karussell", "Dokument-Post", "Folien für LinkedIn", "mach daraus ein Karussell" oder bei einer Idee in Listenform, die als Textpost untergehen würde.
---

# li-carousel-de

Dokument-Posts halten Leser lange, weil jedes Weiterwischen eine Handlung ist.
Das Format belohnt einen Gedanken in Schritten. Es bestraft einen Textpost,
der in Stücke geschnitten wurde. Deutsche Fassung von `li-carousel` aus Jake
Schincariols linkedin-agent-skill (MIT).

## Wann statt Textpost

Ein Karussell, wenn die Idee eine **Abfolge** hat: Schritte, ein Countdown,
eine Entwicklung von vorher zu nachher, ein Modell mit Teilen. Ein Textpost,
wenn die Idee eine Behauptung ist. Eine Behauptung auf acht Folien zu
verteilen ist der häufigste Fehler. Ist es das, was der Nutzer hat, das sagen
und zu `li-post-de` schicken.

## Aufbau

8 bis 12 Folien. Unter 8 ist es ein Textpost. Über 12 steigen viele aus.

```
1        TITEL      der Einstieg, höchstens sechs Wörter, dazu eine Zeile Versprechen
2        WARUM      warum das zählt, in einem Satz
3 bis N  EIN GEDANKE PRO FOLIE. Überschrift mit drei bis sieben Wörtern,
                    darunter höchstens 25 Wörter. Braucht eine Folie einen
                    Absatz, sind es zwei Folien.
N+1      ÜBERSICHT  alles als Liste, damit der Screenshot nützt
LETZTE   AKTION     eine einzige: folgen, Link, Frage. Kein „Kommentiere STICHWORT“.
```

## Regeln für den Folientext

- **Folie 1 entscheidet.** Sechs Wörter, groß. Der Rest rettet keinen Titel,
  bei dem niemand wischt.
- **Folien nummerieren** (3/10). Wer das Ende sieht, liest eher weiter.
- **Keine Folie ist ein Absatz.** Was nicht in 25 Wörter passt, wird geteilt.
- **Die Übersicht ist die, die gescreenshottet wird.** Sie muss allein
  stehen.
- **Name des Nutzers auf jeder Folie**, klein, unten in der Ecke.
  Screenshots reisen ohne Dich.
- **Deutsch:** deutsche Anführungszeichen, keine Gedankenstriche im Satz.
  Deutsche Wörter sind lang, deshalb Überschriften lieber kürzer planen und
  Trennungen prüfen.

## Das PDF bauen

LinkedIn nimmt Dokumente bis 100 MB und 300 Seiten (PDF, PPT, PPTX, DOC,
DOCX; Stand LinkedIn-Hilfe Dezember 2026, vor Gebrauch prüfen). Als Format
hat sich 1080 × 1350 Pixel (4:5) bewährt, weil es im Feed viel Fläche nimmt.
Als HTML bauen und als PDF drucken:

```bash
# eine Seite pro Folie, 1080x1350, ohne Ränder
# dann: Chrome headless --print-to-pdf oder ein anderes HTML-zu-PDF-Werkzeug
```

HTML mit einer `<section>` pro Folie,
`width:1080px; height:1350px; page-break-after:always`, eine Akzentfarbe,
Schrift nicht kleiner als 28px, weil die Folien auf dem Handy klein gelesen
werden. Gibt es im Projekt ein Corporate Design oder einen Design-Skill, den
benutzen und keine eigene Palette erfinden.

## Ausgabe

Erst den Folientext als nummerierte Liste, in zehn Sekunden lesbar. Dann den
**Begleittext** für den Post: Auch ein Karussell braucht zwei bis drei Zeilen
darüber, das ist der eigentliche Einstieg im Feed. Beides durch humanizer-de
(im Paket unter `../humanizer-de/`). Das PDF erst bauen, wenn der Nutzer den
Text freigegeben hat.

Nichts wird bei LinkedIn hochgeladen. Der Nutzer postet das PDF selbst.
