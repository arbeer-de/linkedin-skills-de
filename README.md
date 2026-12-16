# humanizer-de

Entfernt KI-Spuren aus deutschen Texten und prüft den Entwurf mit fünf lokalen
Tests. Läuft als Claude-Skill oder als zwei einfache Python-Skripte, ohne
Abhängigkeiten, ohne Netzwerk, ohne API-Schlüssel.

Deutsche Fassung von `li-human` aus
[Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill).
Das Original ist auf englische Texte ausgelegt: englische Floskelliste, gerade
Anführungszeichen statt typografischer. Diese Fassung arbeitet mit deutscher
Typografie und einer deutschen Liste.

## Was es macht

**Automatisch geändert**

- Unsichtbare Zeichen (Nullbreiten-Zeichen, bedingte Trennstriche, BOM,
  Tag-Zeichen) werden gelöscht, Sonder-Leerzeichen werden normale Leerzeichen.
- Geviertstrich und Gedankenstrich im Satz werden Komma, Bis-Strich zwischen
  Zahlen wird Bindestrich (9-17 Uhr).
- Deutsche Anführungszeichen „…“ und ‚…‘ bleiben, englische “…” werden zu „…“.
- Einige sichere Wörter werden getauscht (darüber hinaus -> außerdem,
  nahtlose -> reibungslose), Bühnensätze wie „Lass das mal sacken.“ gestrichen.

**Nur gemeldet**, weil ein mechanischer Tausch im Deutschen Wortstellung und
Kasus zerstört: Floskeln wie „In der heutigen schnelllebigen Welt“, „spielt
eine zentrale Rolle“, „Mehrwert“, und Strukturmuster wie „Nicht nur X, sondern
Y“, rhetorische Ein-Wort-Fragen, Dreierreihen, Hashtag-Wände,
„Kommentiere STICHWORT“-Köder.

## Benutzen

```bash
python3 humanize_de.py entwurf.txt -o sauber.txt --bericht   # bereinigen, Änderungen zeigen
python3 detect_de.py entwurf.txt                              # fünf Prüfungen
python3 detect_de.py entwurf.txt sauber.txt                   # vorher/nachher
```

Als Claude-Skill: den Ordner als Skill hinzufügen. Die Anleitung für Claude
steht in [SKILL.md](SKILL.md).

## Die fünf Prüfungen

| Prüfung | misst |
| --- | --- |
| STREUUNG | Schwankung der Satzlängen |
| KONKRET | Zahlen, Kürzel in Versalien, Monate, Wochentage, Uhr, Euro, Prozent |
| FLOSKELN | Treffer aus `floskeln.json` pro 100 Wörter |
| SPUREN | unsichtbare Zeichen, Striche, englische Anführungszeichen, Auslassungszeichen |
| STIMME | Abtönungspartikeln (mal, halt, doch), Personalpronomen, Strukturmuster |

Das sind Faustregeln, die auf dem eigenen Rechner laufen. Sie sind kein
GPTZero, Originality, Copyleaks, Winston oder Turnitin, rufen deren Dienste
nicht auf und können deren Urteil nicht vorhersagen.

## Die Liste

`floskeln.json` ist eine eigene Zusammenstellung, keine Studie. Sie soll
bearbeitet werden: Einträge unter `ersetzen` werden getauscht, unter
`markieren` nur gemeldet, unter `saetze_streichen` als ganzer Satz gelöscht.

## Lizenz

MIT, wie das Original. Siehe [LICENSE](LICENSE).
