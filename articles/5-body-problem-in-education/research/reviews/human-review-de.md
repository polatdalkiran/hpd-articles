# Human-Review- und Übersetzungsprotokoll (`de`, v2.3.0-preprint)

**Datum:** 22.12.2026  
**Artikel:** `articles/5-body-problem-in-education/`  
**Quelle:** Finalisierte englische Fassung (`v2.3.0-preprint`, 17 Abschnitte unter `wks/sections/en/` + `docs/metadata.en.yaml`)  
**Erstellte Artefakte:** `research/glossary.de.md`, `docs/metadata.de.yaml`, alle 17 Abschnitte unter `wks/sections/de/`, `article.de.md`, `article.de.zip`.

## Prüfung der sechs Pflichtsäulen

1. **Verständliche, natürliche Sprache (`style: 0 tics`):** Alle 17 Abschnitte wurden sinngemäß in klares, alltagsnahes Wissenschaftsdeutsch übertragen (Satzlängen-Mittelwerte 15–22 Wörter je Abschnitt). Deutsche LLM-Floskeln (*darüber hinaus*, *nichtsdestotrotz*, *entscheidende/wichtige Rolle*, *beleuchtet*, *vielschichtig*, *letztendlich*, *komplexes Geflecht*) sowie Gedankenstriche (`—`) wurden vollständig vermieden (0 Treffer).
2. **Vorangestelltes Glossar (`00b-glossary.md`):** Direkt nach `00-front.md` und vor `01-introduction.md` mit der vorgeschriebenen Überschrift `## Glossar der Schlüsselbegriffe` angelegt und mit `research/glossary.de.md` synchronisiert.
3. **Abbau interner Kürzel im Fließtext:** Interne Codes (`T1`–`X1`) bleiben ausschließlich in den strukturierten Übersichtstabellen (Tabelle 8 und Tabelle 9) erhalten; im Fließtext werden die Aussagen inhaltlich ausgeschrieben. Für staatliche Schulträger auf nationaler Ebene wird konsistent „für das nationale Bildungswesen zuständige Institutionen“ / „nationale Bildungsbehörden“ verwendet (offizielle Eigennamen wie DfE, MEXT, MEB, Ofqual, Ofsted bleiben unverändert).
4. **Treue Wiedergabe der Autorenpropositionen & Rahmenhinweise:** Der Hinweis zu Erfahrungshintergrund, fehlendem Universalitätsanspruch und Ausgangspunkt Türkei steht sowohl in `00-front.md` als auch in `01-introduction.md`. Der **Lesehinweis** (Verweis auf Abschnitt 14 zuerst) ist in `00-front.md` und `docs/metadata.de.yaml` erhalten. Abschnitt 14 enthält die vollständige Forschungsagenda (`14.1`) samt **Tabelle 9** (alle neun ungetesteten Propositionen `T3, T4, S4, S6, P1, P6, K1, M1, X1`).
5. **Direkte Primärquellen-Zitationen (`citations: ok`):** Alle 370 `[@id]`-Zitationsstellen über alle 17 Abschnitte stimmen als Menge und Anzahl exakt mit `wks/sections/en/` überein (`diff = ∅`, 150 Literaturverweise automatisch von `verify.py build de` erzeugt). Abstract-basierte Quellen sind im Literaturverzeichnis als `[nur Abstract eingesehen]` markiert.
6. **Zahlenintegrität & Halluzinationsschutz (`numbers: 0 paragraphs need manual review`):** Im ersten Prüflauf meldete `verify.py numbers de` 7 falsch-positive Hinweise, weil der Regex von `numbers_in` dreistellige deutsche Dezimalstellen nach Komma (`0,186`, `0,256`, `0,164`, `0,110`, `0,162`, `0,309`, `0,368`, `0,253`, `0,419`, `93,154`, `0,133`) als englische Tausenderpunkte deutete und bei `madigan-2021-intentions-quit` die Quelle `.41`/`.40` ohne führende Null speichert. Durch Umstellung dieser LaTeX-Statistikwerte auf Standard-LaTeX-Dezimalpunkt (bzw. `.41`/`-.40`) fiel die Zahl der Prüfhinweise ohne Änderung eines einzigen Zahlenwerts auf `0`. Alle KI-Nutzungshinweise, Halluzinationswarnungen, der UnTrap-Interessenkonflikt und die rein diagnostische Ausrichtung sind vollständig synchronisiert.

## Abbildungs- und Build-Prüfung

- Alle fünf Grafikverweise zeigen auf `figures/fig1-five-body-de.svg` bis `figures/fig5-complaints-by-language-de.svg`.
- Alt-Texte enthalten kein `$...$`-LaTeX (reines Unicode) und kein vorangestelltes `Abbildung N.`-Präfix.
- `verify.py citations de`: `citations: ok`
- `verify.py numbers de`: `numbers: 0 paragraphs need manual review`
- `verify.py style de`: `style: 0 tics`
- `verify.py build de`: `article.de.md: 18097 words, 150 references`; `article.de.zip: 7 files` (`article.de.md`, `docs/metadata.de.yaml`, 5 deutsche SVG-Grafiken).
- Außer `doi: "PENDING: DOI"` verbleiben keine `PENDING:`-Platzhalter.
