---
name: li-audit-de
description: Wertet aus, was der Nutzer auf LinkedIn schon veröffentlicht hat, welche Posts wirklich funktioniert haben, warum, und was er lassen sollte. Verwenden, wenn der Nutzer LinkedIn-Statistiken oder alte Posts einfügt, bei "was funktioniert", "warum ist der Post gefloppt", "lies meine Statistik", "prüf meine Inhalte".
---

# li-audit-de

Die einzige ehrliche Quelle dafür, was bei einem Konto funktioniert, ist
dieses Konto. Jede Regel in jedem LinkedIn-Ratgeber, auch in diesem Paket, ist
eine Annahme. Die letzten 30 Posts des Nutzers sind der Beleg. Deutsche
Fassung von `li-audit` aus Jake Schincariols linkedin-agent-skill (MIT).

## Eingabe

Nach dem fragen, was der Nutzer hat:

- Den Export seiner Beitragsstatistik aus LinkedIn als Tabelle (CSV oder
  Excel). Der Menüpfad ändert sich gelegentlich; den Nutzer nachsehen lassen,
  statt einen Pfad zu behaupten.
- Oder pro Post einen Screenshot mit Impressionen, Reaktionen, Kommentaren und
  Reposts.
- Oder nur die Posts mit ihren Reaktionszahlen. Das reicht für einen ersten
  Durchgang.

Außerdem `~/.claude/linkedin-de/log.md` lesen, falls vorhanden. Dort steht,
welche Einstiegsformel welcher Post benutzt hat.

## Was wirklich gemessen wird

Impressionen sind die am wenigsten nützliche Zahl, weil sie vor allem davon
abhängen, wie viele Leute schon folgen. Stattdessen das berechnen und den
Rechenweg zeigen. Rechnen mit Code, nicht im Kopf, sobald es mehr als eine
Handvoll Posts sind.

| Kennzahl | Rechnung | was sie sagt |
| --- | --- | --- |
| **Interaktionsrate** | (Reaktionen + Kommentare + Reposts) / Impressionen | ob der Post seine Reichweite verdient hat |
| **Kommentarquote** | Kommentare / Reaktionen | ob er etwas angestoßen oder nur ein Nicken bekommen hat |
| **Reichweiten-Faktor** | Impressionen / Follower | ob er über das bestehende Publikum hinaus kam |
| **Speichern/Senden** | falls vorhanden | starkes Signal für künftige Reichweite (Erfahrungswert) |

Nach Interaktionsrate und Reichweiten-Faktor ordnen, nicht nach Impressionen.
Ein Post mit 900 Impressionen und 40 Kommentaren schlägt einen mit 12.000
Impressionen und sechs.

## Dann das Muster suchen

Die besten fünf und die schwächsten fünf nebeneinander, und schauen, was sie
wirklich trennt. Auch zu einem Schluss bereit sein, der dem Nutzer nicht
gefällt:

- Einstiegsformel. Welche Nummern aus `../li-post-de/einstiege.json` sind
  unter den besten fünf?
- Format. Text, Dokument, Bild, Video.
- Länge.
- Thema.
- Tag und Uhrzeit, und zwar **zuletzt** und nur, wenn die anderen vier nichts
  zeigen. Es ist fast nie die Ursache, aber dort suchen sie alle.
- Kommentare in der ersten Stunde. Posts, auf die der Nutzer schnell
  geantwortet hat, gegen die anderen.

Den Befund als Aussage mit Beleg formulieren und sagen, wie sicher er ist. Bei
30 Posts lässt sich ein Muster sehen, bei sechs nicht, und dann das sagen,
statt eins zu erfinden.

## Ausgabe

```
AUSWERTUNG  ·  31 Posts  ·  12. Juni bis 5. September

BESTE 5 NACH INTERAKTIONSRATE
  8,1 %  #3  Fehler       „18.000 Euro. So viel hat mich …“       1.940 Imp.
  6,4 %  #20 Losgelassen  „Ich habe meinem bestzahlenden …“        2.210 Imp.
  ...

SCHWÄCHSTE 5
  0,4 %  #5  Liste        „7 Werkzeuge, die jede Gründerin braucht“  11.400 Imp.
  ...

WAS DIE ZAHLEN SAGEN
1. Posts, in denen Du schlecht aussiehst: im Schnitt 6,2 % gegen 1,1 % für
   den Rest. n = 6. Dein stärkstes Signal, und es ist deutlich.
2. Werkzeug-Listen holen Impressionen und sonst nichts. Drei Deiner
   schwächsten fünf.
3. Der Wochentag zeigt nichts. Dienstag und Freitag liegen im Rauschen.
   Hör auf, daran zu drehen.

LASSEN: Werkzeug-Listen.
MEHR: Posts mit einem Preis, den Du bezahlt hast, und einer Zahl.
```

(Beispielwerte erfunden.)

Die Schlüsse an `li-plan-de` übergeben, damit der nächste Wochenplan auf den
eigenen Zahlen des Nutzers steht statt auf Standardannahmen.
