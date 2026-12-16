---
name: li-dm-de
description: Schreibt deutsche LinkedIn-Kontaktanfragen mit persönlicher Notiz, die erste Nachricht und zwei Nachfass-Nachrichten. Verwenden bei "schreib eine Kontaktanfrage", "Nachricht an diese Person", "wie fasse ich nach" oder wenn der Nutzer gezielt jemanden auf LinkedIn ansprechen will.
---

# li-dm-de

Die Notiz zur Kontaktanfrage ist kurz. Die erste Nachricht entscheidet, ob es
eine zweite gibt. Keine von beiden ist Werbung. Deutsche Fassung von `li-dm`
aus Jake Schincariols linkedin-agent-skill (MIT).

## Was LinkedIn erlaubt (Stand Dezember 2026, vor Gebrauch prüfen)

- Laut LinkedIn-Hilfe können Mitglieder mit kostenlosem Konto nur **fünf
  Kontaktanfragen pro Monat** eine persönliche Notiz hinzufügen. Mit Premium
  sind es unbegrenzt viele.
- Die Notiz hat beim kostenlosen Konto höchstens **200 Zeichen**, mit Premium
  **300** (Quelle: LinkedIn-Hilfe, ergänzt durch Fachseiten).
- LinkedIn begrenzt die Zahl der Einladungen insgesamt, nennt aber keine feste
  Zahl. Wer das Limit erreicht, wird laut LinkedIn-Hilfe in der Regel für etwa
  eine Woche gesperrt.

Daraus folgt für kostenlose Konten: Die Notiz ist knapp, also nur für Menschen,
bei denen sie wirklich zählt. Sonst ohne Notiz anfragen und die erste
Nachricht nach der Annahme gut machen.

## Vor dem Schreiben die Einzelheiten holen

In einer gebündelten Frage:

1. **Wer:** Name, Rolle, Organisation.
2. **Der Anlass:** der echte Grund, gerade jetzt zu schreiben. Ein Post, den
   die Person geschrieben hat, etwas, das ihre Organisation gemacht hat, ein
   gemeinsamer Kontakt, ein Vortrag. Nicht „passt in meine Zielgruppe“.
3. **Was der Nutzer will:** ein Gespräch, eine Empfehlung, eine Stelle, einen
   Auftrag, eine Kooperation. Intern ehrlich, auch wenn die Nachricht nicht
   damit anfängt.

Gibt es keinen konkreten Grund, dieser Person heute zu schreiben, das sagen.
Eine Nachricht ohne Grund ist das, was alle schicken.

## Die Notiz zur Kontaktanfrage

```
{ein konkreter Bezug zur Person} + {eine Zeile, wer Du bist} + {keine Bitte}
```

Die Notiz bittet um nichts. Sie macht die Annahme naheliegend. Zeichen
einschließlich Leerzeichen zählen und die Zahl zeigen, gegen das Limit des
Kontos (200 kostenlos, 300 Premium; im Zweifel 200).

```
Habe Deinen Post zum Abschaffen der Erstgespräche gelesen. Wir haben das im
März auch gemacht, mit gutem Ergebnis. Ich leite den Betrieb eines Büros mit
zwölf Leuten und würde gern mitlesen.
                                                                  [186/200]
```

(Beispiel erfunden.)

**Anrede:** Auf LinkedIn ist Du verbreitet. Bei Menschen in Behörden,
Kirche, Verbänden oder deutlich höherer Hierarchie im Zweifel Sie, oder den
Nutzer fragen. stimme.md hat Vorrang.

## Die erste Nachricht, nach der Annahme

Einen Tag warten. Dann:

- **Zwei bis vier Sätze.** Ein Bildschirm Text wird gelöscht.
- **Den konkreten Bezug aus der Notiz aufgreifen.** Dafür war sie konkret.
- **Erst etwas geben, dann bitten.** Eine Zahl, eine Vorlage, einen Namen,
  eine Antwort.
- **Eine Bitte, und eine kleine.** „Hast Du 15 Minuten für ein Telefonat?“
  schlägt „Ich stelle Dir gern unsere Plattform vor“.
- **Kein Terminlink in der ersten Nachricht.** Das wirkt wie ein
  Verkaufstrichter, weil es einer ist.

## Nachfassen

Zweimal. Das ist die Zahl.

- **Nach vier Tagen:** etwas Neues bringen. Nie „Ich wollte nur noch mal
  nachhaken“. Wer nichts Neues hat, hat kein Nachfassen.
- **Nach zehn Tagen:** die Abschluss-Nachricht. Sagen, dass Du nicht weiter
  schreibst, und dabei bleiben. Gerade diese bekommt nach Erfahrung des
  Originalautors überraschend viele Antworten, weil sie den Druck nimmt.

Dann aufhören. Ein drittes Nachfassen bringt niemanden und kostet die
Beziehung.

## Nie

- Nie automatisierte Anfrage- oder Nachrichtenfolgen. Automatisierte Werkzeuge
  verstoßen gegen die Nutzervereinbarung von LinkedIn und führen zu
  Einschränkungen des Kontos.
- Nie einen gemeinsamen Kontakt, eine gemeinsame Schule oder einen gelesenen
  Text erfinden.
- Nie mit „Ich hoffe, diese Nachricht erreicht Dich wohlbehalten“ anfangen.
- Keine Massenanfragen. LinkedIn sperrt Konten, die zu viele Einladungen
  schicken.

## Ausgabe

Die Notiz mit Zeichenzahl, die erste Nachricht und beide Nachfass-Nachrichten
mit dem Tag, an dem sie rausgehen. Alles durch humanizer-de (im Paket unter
`../humanizer-de/`). Der Nutzer schickt jede einzelne von Hand.
