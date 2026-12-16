# linkedin-skills-de

Elf Claude-Skills für LinkedIn auf Deutsch. Kostenlos, MIT-Lizenz, ohne
Anmeldung, ohne API-Schlüssel, ohne Kommentar-Stichwort und ohne DM.

Deutsche Fassung von
[Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill).
Das Original ist für englische Texte gebaut. Hier ist alles eingedeutscht:
Anleitungen, Einstiegsformeln, Profilbewertung, Du-Anrede, deutsche
Typografie. Und der Humanizer arbeitet mit einer deutschen Floskelliste.

**Nichts wird gepostet.** Die Skills schreiben, Du postest. Es gibt keine
offizielle Schnittstelle, über die man ohne zugelassene Partner-App auf einem
persönlichen Profil posten könnte, und automatisiertes Posten verstößt gegen
die Nutzervereinbarung von LinkedIn.

## Die elf

| Skill | was er macht |
| --- | --- |
| `li-post-de` | Eine Idee wird ein Post. Drei Einstiege aus [21 Formeln](skills/li-post-de/einstiege.json), ein Entwurf, bereinigt, bevor Du ihn siehst. |
| `li-comment-de` | Kommentare unter fremden Posts. Neun Arten, gewählt nach dem, was der Post ist. Nie „Toller Beitrag!“. |
| `li-reply-de` | Antworten unter Deinen Posts. Sortiert in Anfrage, Inhalt, Kollege, Zuspruch, Rauschen. |
| `li-profile-de` | Bewertet Dein Profil mit bis zu 100 Punkten nach [zwölf Kriterien](skills/li-profile-de/bewertung.json) und schreibt neu, was Punkte kostet. |
| `li-plan-de` | Die Woche: was, wann, und mit wem Du Dich austauschst. |
| `li-carousel-de` | Dokument-Posts: Folientexte, Titelfolie, PDF. |
| `li-repurpose-de` | Aus einem Video, Podcast, Artikel oder Transkript wird eine Woche Posts, die jeder für sich stehen. |
| `li-dm-de` | Notiz zur Kontaktanfrage, erste Nachricht, zwei Nachfass-Nachrichten. |
| `li-inbox-de` | Sortiert das Postfach in Anfragen, Recruiter, Kollegen, Bitten, Spam. |
| `li-audit-de` | Wertet aus, was Du schon gepostet hast, nach Interaktionsrate statt Impressionen. |
| `humanizer-de` | Entfernt KI-Spuren aus deutschen Texten und prüft Entwürfe mit fünf lokalen Tests. Alle anderen Skills schicken ihre Entwürfe hierher. |

## Installieren

**In Claude Code**, diesen Satz einfügen:

```
https://github.com/arbeer-de/linkedin-skills-de

Installiere diese Skills und prüfe, ob li-post-de funktioniert.
```

Oder selbst:

```bash
git clone https://github.com/arbeer-de/linkedin-skills-de.git
cp -r linkedin-skills-de/skills/* ~/.claude/skills/
```

Oder als Plugin:

```
/plugin marketplace add arbeer-de/linkedin-skills-de
/plugin install linkedin-de
```

**Im Claude-Chat:** einzelne Skill-Ordner als ZIP-Datei als Skill hinzufügen.
Die beiden Python-Skripte von humanizer-de brauchen eine Umgebung, in der
Claude Code ausführen kann. Ohne sie wendet Claude die Regeln von Hand an.

## Zuerst: Deine Stimme

Zehn Minuten für [`vorlagen/stimme.md`](vorlagen/stimme.md). Nach
`~/.claude/linkedin-de/stimme.md` kopieren und ausfüllen, oder drei eigene
Posts in Claude einfügen und sagen „Schreib meine stimme.md aus diesen Posts“.
Jeder Skill liest diese Datei. Ohne sie klingt alles wie bei allen anderen.

Im Claude-Chat ohne festen Ordner: den Inhalt zu Beginn einfügen oder in einem
Projekt hinterlegen.

## humanizer-de

```bash
python3 skills/humanizer-de/humanize_de.py entwurf.txt -o sauber.txt --bericht
python3 skills/humanizer-de/detect_de.py entwurf.txt sauber.txt
```

**Automatisch geändert:** unsichtbare Zeichen, Geviert- und Gedankenstriche im
Satz (werden Komma), englische Anführungszeichen (werden „…“), einige sichere
Floskeln (darüber hinaus wird außerdem, nahtlose wird reibungslose),
Bühnensätze wie „Lass das mal sacken.“

**Nur gemeldet**, weil ein mechanischer Tausch im Deutschen Wortstellung und
Kasus zerstört: Floskeln wie „In der heutigen schnelllebigen Welt“ oder
„spielt eine zentrale Rolle“, Muster wie „Nicht nur X, sondern Y“, rhetorische
Ein-Wort-Fragen, Dreierreihen, Hashtag-Wände, „Kommentiere STICHWORT“.

**Fünf Prüfungen**, je 0 bis 100: Streuung der Satzlängen, konkrete Angaben,
Floskeldichte, typografische Spuren, persönliche Stimme. Das sind Faustregeln,
die auf Deinem Rechner laufen. Sie sind kein GPTZero, Originality, Copyleaks,
Winston oder Turnitin und können deren Urteil nicht vorhersagen. „Unentdeckbar“
verspricht hier niemand.

Die Floskelliste [`floskeln.json`](skills/humanizer-de/floskeln.json) ist eine
eigene Zusammenstellung und zum Bearbeiten da.

## Was ehrlich dazugehört

- **Zahlen über LinkedIn** (Zeichenlimits, Einladungen, Dokumentgrößen) haben
  den Stand Dezember 2026 und stehen jeweils mit Hinweis in den Skills.
  LinkedIn ändert so etwas. Vor Gebrauch prüfen.
- **Faustregeln** wie Posting-Zeiten, „Links in den ersten Kommentar“ oder die
  Gewichtung der Profilbewertung stammen aus dem Original und sind
  Erfahrungswerte, keine Angaben von LinkedIn. Sie sind als solche markiert.
- **Nichts wird erfunden.** Keine Zahlen, Kunden, Ergebnisse oder Zitate unter
  Deinem Namen. Fehlt etwas, steht `{{Deine Zahl}}` im Entwurf.
- **Beispiele** in den Skills sind erfunden und zeigen nur das Muster.

## Lizenz

MIT, wie das Original. Siehe [LICENSE](LICENSE).
