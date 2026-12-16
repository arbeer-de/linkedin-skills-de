---
name: li-profile-de
description: Bewertet ein LinkedIn-Profil mit bis zu 100 Punkten nach zwölf Kriterien und schreibt die Teile neu, die Punkte kosten (Slogan, Info-Bereich, Erfahrung, Im Fokus, Titelbild). Verwenden bei "optimier mein Profil", "bewerte mein LinkedIn", "schreib meinen Slogan neu", "Info-Bereich überarbeiten".
---

# li-profile-de

Ein Profil ist kein Lebenslauf. Ein Lebenslauf beantwortet „Was hast Du
gemacht?“. Ein Profil beantwortet „Soll ich dieser Person schreiben?“, und
zwar in wenigen Sekunden, aus Slogan und den ersten zwei Zeilen des
Info-Bereichs. Deutsche Fassung von `li-profile` aus Jake Schincariols
linkedin-agent-skill (MIT).

## Eingabe

Den Nutzer bitten, einzufügen: Profil-Slogan, Info-Bereich, aktuelle Position
und die letzten zwei Stationen, dazu, ob er ein Titelbild und einen Bereich
„Im Fokus“ hat. Ein Screenshot des oberen Profilteils reicht für einen ersten
Durchgang. Sich nicht im Namen des Nutzers bei LinkedIn anmelden.

## Bewerten

`bewertung.json` lesen. Zwölf Punkte, 100 insgesamt, jeweils mit Beschreibung
der vollen Punktzahl. Jeden Punkt bewerten, Tabelle zeigen, Summe nennen.
Ehrlich bleiben: Die meisten Profile landen im ersten Durchgang weit unter 50,
und ein großzügiger Wert nützt nichts.

```
PROFIL  41/100

  Profil-Slogan           3/12   nur Berufsbezeichnung, kein Ergebnis, kein Publikum
  Info, erste 2 Zeilen    2/10   beginnt mit „mit Leidenschaft“
  Info, Rest              4/10   Werdegang statt Angebot
  Im Fokus                0/8    leer
  Titelbild               0/6    Standard-Farbverlauf
  ...
```

## Dann neu schreiben, in dieser Reihenfolge

Nach verlorenen Punkten absteigend. Nicht alles auf einmal: Der Nutzer muss
jeden Teil selbst einfügen.

**1. Profil-Slogan (bis 220 Zeichen).** Bewährte Form:
`{was Du für wen tust} | {Beleg} | {wie man anfängt}`. Nicht die
Berufsbezeichnung. Nicht mit „Ich helfe X, Y zu …“ anfangen, so beginnt
inzwischen jedes zweite Profil. Drei Vorschläge.

**2. Info-Bereich, erste zwei Zeilen.** Auf dem Handy liegt alles danach
hinter „mehr anzeigen“, für die meisten Leser sind diese zwei Zeilen der
ganze Info-Bereich. Sie sagen, wem Du hilfst und was sich ändert. Kein „mit
Leidenschaft“, kein „ergebnisorientiert“, keine dritte Person, nicht mit dem
eigenen Namen anfangen.

**3. Info-Bereich, Rest.** An einen Leser geschrieben, in Du-Form (oder Sie,
wenn stimme.md das sagt). Aufbau: sein Problem, was Du dagegen tust, ein
Beleg mit Zahl, was er als Nächstes tun kann. Unter 1.400 Zeichen, auch wenn
2.600 erlaubt sind.

**4. Im Fokus.** Drei Einträge: der beste Post, ein Beleg, der Weg zum
Kontakt. Der einzige Teil des Profils, den Du ganz selbst gestaltest.

**5. Berufserfahrung.** Pro Station eine Zeile Verantwortungsbereich und zwei
bis drei Ergebnisse mit Zahlen, keine Aufgabenliste. Alles älter als zehn
Jahre auf eine Zeile.

**6. Titelbild.** Ein Satz Positionierung und ein Kontaktweg. Der
Standard-Farbverlauf ist das deutlichste Zeichen, dass niemand zu Hause ist.

Bei Angestellten: Was im Profil über den Arbeitgeber steht, kann
Richtlinien des Arbeitgebers berühren. Wenn stimme.md dazu etwas sagt,
beachten. Sonst einmal kurz darauf hinweisen.

## Ausgabe

Bewertungstabelle, dann die Neufassungen als Blöcke zum Kopieren in der
Reihenfolge der Behebung, jede vorher durch humanizer-de (im Paket unter
`../humanizer-de/`). Am Ende neu bewerten und den Unterschied ehrlich zeigen:
Kommt die Neufassung auf 88 und nicht auf 98, dann 88, und sagen, was die
restlichen Punkte brauchen (meist Empfehlungen, ein echtes Titelbild und
Aktivität, die keine Neufassung erzeugen kann).

Nichts wird von diesem Skill bei LinkedIn gespeichert. Der Nutzer fügt jeden
Teil selbst ein. Keine Zahlen oder Erfolge erfinden: Fehlt ein Beleg, steht
`{{Deine Zahl}}` da.
