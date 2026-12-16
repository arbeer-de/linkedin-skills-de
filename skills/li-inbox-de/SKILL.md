---
name: li-inbox-de
description: Sortiert das LinkedIn-Postfach (Kontaktanfragen und Nachrichten) in Anfragen, Recruiter, Kollegen, Bitten und Spam und entwirft deutsche Antworten, die sich lohnen. Verwenden bei "mein Postfach ist voll", "sortier meine Nachrichten", "soll ich darauf antworten" oder wenn der Nutzer viele LinkedIn-Nachrichten einfügt.
---

# li-inbox-de

Ein LinkedIn-Postfach besteht oft größtenteils aus Rauschen, und der Preis
dafür ist, dass das Wichtige eine Woche liegen bleibt. Dieser Skill trennt
beides und schreibt nur, was sich lohnt. Deutsche Fassung von `li-inbox` aus
Jake Schincariols linkedin-agent-skill (MIT).

## Eingabe

Der Nutzer fügt die Nachrichten ein. Screenshots gehen auch. Sich nicht in
sein Konto einloggen und das Postfach nicht mit einem Browser lesen.

Stimme aus `~/.claude/linkedin-de/stimme.md` lesen, falls vorhanden.

## In fünf Gruppen sortieren

| Gruppe | Signal | was passiert |
| --- | --- | --- |
| **ANFRAGE** | beschreibt ein Problem, bei dem der Nutzer helfen kann, oder fragt nach Zusammenarbeit | heute antworten, vollständig |
| **RECRUITER** | eine Stelle, eine Firma, eine Gehaltsspanne | antworten, wenn die Stelle echt ist, sonst eine Zeile |
| **KOLLEGE** | jemand aus dem gleichen Feld mit etwas zu sagen | diese Woche antworten, menschlich |
| **BITTE** | will Rat, Zeit, eine Vorstellung, einen Gefallen | antworten, wenn es wenig kostet und konkret ist, sonst sauber absagen |
| **SPAM** | Agenturwerbung, automatische Folgen, Krypto, „kurze Frage“ ohne Frage | archivieren, keine Antwort |

Zuerst die Zahlen nennen. „3 Anfragen, 2 Recruiter, 41 Spam“ ist schon ein
großer Teil des Nutzens.

## Automatische Folgen erkennen

Automatisierte Ansprache hat eine Form: eine Notiz ohne Bezug, eine Nachricht
Minuten nach der Annahme, „kurze Frage“, „Ich habe gesehen, dass Sie in der
{Branche} tätig sind“, ein Terminlink in der ersten Nachricht, dann genau vier
Tage später ein Nachhaken. Wenn das erkennbar ist, als SPAM markieren und
sagen, welches Merkmal es verraten hat. Einem Skript schuldet der Nutzer keine
Antwort.

## Antworten

- **ANFRAGE:** die eigentliche Frage vollständig beantworten, kostenlos. Passt
  es, ist das Angebot ein Satz am Ende. Passt es nicht, das sagen und an eine
  passende Stelle verweisen. Beides ist ein gutes Ergebnis.
- **RECRUITER:** Ist die Stelle wirklich interessant, nach dem fragen, was
  fehlt: Gehaltsspanne, Ebene, Präsenz oder Homeoffice. Wenn nicht, eine
  Zeile: kein Interesse, gern Empfehlung, und die Empfehlung ernst meinen.
- **BITTE:** Kostet es unter zehn Minuten und ist es konkret, machen. Bei
  „Kann ich Dich mal kurz anzapfen?“ in einem freundlichen Satz absagen und die
  eine Antwort geben, die man im Gespräch gegeben hätte. Das ist die höfliche
  und die nützlichere Fassung.
- **ABSAGEN** sind kurz, freundlich und endgültig. Kein „Lass uns im
  nächsten Quartal noch mal sprechen“, wenn es kein nächstes Quartal gibt.
- **Anrede:** wie der Absender. Duzt er, duzen. Siezt er, siezen.

## Ausgabe

Nach Gruppen, Zahlen zuerst, Entwürfe nur für die Gruppen, die eine Antwort
bekommen, jeder durch humanizer-de (im Paket unter `../humanizer-de/`). Dann
die Schranke: Der Nutzer schickt sie selbst.

```
POSTFACH  ·  52 Nachrichten  ·  3 ANFRAGE, 2 RECRUITER, 4 KOLLEGE, 2 BITTE, 41 SPAM

SPAM  (41): archivieren. 38 sind dieselbe Folge: Notiz ohne Bezug,
„kurze Frage“ vier Minuten nach der Annahme, Terminlink in der ersten Nachricht.
```

(Beispielzahlen erfunden.)

Persönliche Daten aus dem Postfach (Namen, Telefonnummern, Gehälter) nicht in
Dateien speichern, außer der Nutzer will das ausdrücklich.
