# Audit de traduction et de révision en langage clair (`fr`, `v2.3.0-preprint`)

- **Article :** `articles/5-body-problem-in-education/`
- **Langue cible :** Français (`fr`), traduit depuis la version anglaise finalisée `v2.3.0-preprint` (`22.12.2026`).
- **Date d'audit :** `22.12.2026`
- **Fichiers produits :** `research/glossary.fr.md`, `docs/metadata.fr.yaml`, 17 sections sous `wks/sections/fr/`, `article.fr.md` (22589 mots, 150 références), `article.fr.zip` (7 fichiers).

## Contrôle des six piliers (`human-review` et `multilingual-translation`)

1. **Langage clair et accessible (zéro tic IA)**
   - Prose française naturelle et directe, phrases découpées (moyennes de 20 à 30 mots selon les sections, `verify.py style fr` : `0 tics`).
   - Zéro tiret cadratin (`—`), zéro cliché LLM français (*néanmoins*, *il convient*, *force est de constater*, *crucial*, *primordial*, *tapisserie*, *multifacette*, *paysage*, *met en lumière*, *en outre*, *par conséquent*, *de surcroît*).
   - Suppression de « *Notons que* » dans `09-complaints.md` ; développement explicite de *LDA*, *BERT* et *Gaokao* dans `09-complaints.md` et `11-tried-solutions.md`.
   - Emploi systématique de « institutions responsables de l'éducation nationale » / « autorités nationales d'éducation » à la place de la formule générique « ministère de l'éducation » (les sigles officiels DfE, MEXT, MEB sont conservés).

2. **Glossaire avant l'introduction (`wks/sections/fr/00b-glossary.md`)**
   - Titre conforme : `## Glossaire des termes clés`.
   - 17 termes clés traduits en langage simple, placés immédiatement après `00-front.md` et avant `01-introduction.md`.
   - Table bilingue (`en` → `fr`) enregistrée dans `research/glossary.fr.md`.

3. **Réduction des codes internes dans la prose**
   - Les concepts sont reformulés en contexte dans la prose narrative ; les identifiants formels (`T1–X1`) restent cantonnés aux tableaux synthétiques (Tableau 8 et Tableau 9).

4. **Fidélité aux propositions de l'auteur, au cadre de non-universalité et au guide de lecture**
   - Note de portée expérientielle, non-universalité et ancrage initial en Türkiye conservée en tête de `00-front.md` et `01-introduction.md` ainsi que dans `14-conclusion.md`.
   - **Guide de lecture** orientant vers la Section 14 préservé dans `00-front.md` et `docs/metadata.fr.yaml`.
   - Section 14.1 complète avec le **Tableau 9** couvrant les 9 propositions non testées (`T3, T4, S4, S6, P1, P6, K1, M1, X1`).
   - Posture strictement diagnostique et mention du conflit d'intérêts (`UnTrap`) maintenues dans les métadonnées, `13-limitations-ethics.md` et `15-statements.md`.

5. **Intégrité des citations primaires directes**
   - `verify.py citations fr` : `citations: ok`.
   - Contrôle de parité exacte `en` vs `fr` sur les 17 sections : **0 écart de citation**, **150 clés citées uniques** (après rétablissement de la double occurrence de `[@liu-2026-double-reduction-microblog-discourse]` dans `09-complaints.md`).
   - Bibliographie française générée automatiquement par `verify.py build fr` avec mention `[résumé uniquement consulté]` le cas échéant.

6. **Garde-fous anti-hallucination, chiffres, figures et métadonnées**
   - `verify.py numbers fr` : `0 paragraphs need manual review`.
   - Équations LaTeX (`$...$`), tailles d'échantillon (`n`), intervalles de confiance et unités conservés intégralement.
   - Liens figures pointant exclusivement vers `figures/fig1-five-body-fr.svg` .. `figures/fig5-complaints-by-language-fr.svg`, sans `$...$` dans le texte alternatif (symboles Unicode simples) et sans préfixe `Figure N.`.
   - `docs/metadata.fr.yaml` valide YAML avec toutes les clés requises (`version: "2.3.0-preprint"`, `date: "22.12.2026"`, `doi: "PENDING: DOI"`, 10 mots-clés).
   - Politique d'utilisation de l'IA et avertissement sur les hallucinations synchronisés entre `00-front.md`, `docs/metadata.fr.yaml` et `15-statements.md`.

## Résultats de vérification automatisée

```text
citations: ok
numbers: 0 paragraphs need manual review
style: 0 tics
article.fr.md: 22589 words, 150 references
article.fr.zip: 7 files (article.fr.md, docs/metadata.fr.yaml, 5 SVG figures)
Parity check: 17 files, 0 citation diffs, 150 unique cited keys
```
