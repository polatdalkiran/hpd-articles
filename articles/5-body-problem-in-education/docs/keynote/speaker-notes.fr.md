---
title: "Le problème à cinq corps de la scolarité : notes de présentation et de séminaire"
author: "H.P. Dalkıran"
date: "22.12.2026"
version: "2.3.0-preprint"
license: "Creative Commons Attribution 4.0 International (CC BY 4.0)"
source_article: "article.fr.md"
source_doi: "PENDING: DOI"
generator_agent: "stage-architect"
---

# Le problème à cinq corps de la scolarité : notes de présentation et de séminaire

> **Dossier de présentation (`stage-architect`) :** Synchronisé 1:1 avec [`deck-spec.fr.json`](deck-spec.fr.json) et la présentation 16:9 compilée [`deck.fr.pptx`](deck.fr.pptx).  
> **Prépublication source :** [`article.fr.md`](../../article.fr.md) (`v2.3.0-preprint`, `22.12.2026`) | **DOI :** `PENDING: DOI` | **Dépôt :** <https://github.com/polatdalkiran/hpd-articles/>  
> **Durée cible :** `19:00` (16 diapositives ; extensible en séminaire de 45 à 60 min grâce aux notes pédagogiques)  
> **Public :** Chercheurs en éducation, chefs d'établissement, enseignants, étudiants de master, analystes des politiques publiques, parents et promotions de formation des enseignants.  
> **Titre complet du manuscrit :** *Le problème à cinq corps de la scolarité : comment les exigences liées aux devoirs et à l'évaluation circulent entre autorités nationales d'éducation, écoles, enseignants, parents et élèves*

> **Cadrage épistémique et posture strictement diagnostique :**  
> Cette présentation reste **strictement diagnostique** : elle ne recommande **aucune** solution politique, pédagogique ou logicielle. Aucune des 26 propositions de l'auteur n'est présentée comme universelle ; chacune constitue une inférence analytique tirée des observations personnelles de l'auteur ancrées au départ en Türkiye, proposée pour examiner ses échos internationaux et encourager des études ancrées dans chaque culture et chaque région. **Conflit d'intérêts potentiel déclaré :** l'auteur (H.P. Dalkıran) développe **UnTrap**, un logiciel éducatif centré sur la métacognition des élèves et le suivi des devoirs. Des instruments d'IA non-auteurs (Antigravity / Claude) ont aidé au codage de recherche et à la rédaction sous supervision humaine continue.

## Architecture narrative

| Acte | Diapositives | Durée | Rythme et mode scénique |
|---|---|---|---|
| **Acte I : accroche et cadrage** | 01–05 | `00:00–06:10` | Ouverture chaleureuse (Ken Robinson) -> positionnalité et guide de lecture (Brené Brown) -> révélation `4,6 h` vs `13,9 h` (Hans Rosling) -> carte du système à cinq corps et piège de capacité (`fig1`, `fig2`) |
| **Acte II : épreuve des faits** | 06–12 | `06:10–14:35` | Portée de la revue (275 sources, 320 citations vérifiées) -> idée reçue vs données au bureau de l'enseignant -> élèves et IA -> table de la cuisine et autorités nationales -> corpus social principal de 18 695 publications (`fig3`, `fig4`, `fig5`) |
| **Acte III : verdicts, agenda et conclusion** | 13–16 | `14:35–19:00` | Révélation du score `0 / 26` -> agenda de recherche de la **Section 14** (9 propositions non testées, Tableau 9) -> limites, éthique et déclaration UnTrap -> retour à la question d'ouverture |

---

## Notes détaillées par diapositive

### Diapositive 01 : *Le problème à cinq corps de la scolarité* (`layout: title`)
- **Minutage et rythme :** `[00:00–00:50 | Chaleureux, posé]`
- **Indication scénique :** `[SE PLACER AU CENTRE] [PAUSE 2s avant de parler]`
- **Texte parlé :**
  > Imaginez cinq piles de cahiers posées sur le bureau d'un enseignant un mardi soir. Donner dix questions a pris trois minutes. Vérifier honnêtement chaque réponse prend des heures. Ce soir, nous n'allons accuser ni les enseignants, ni les élèves, ni les parents, ni les écoles, ni les ministères. Nous allons suivre un fait très simple : le coût asymétrique de vérification, au fil de ses déplacements entre cinq groupes liés : les autorités nationales d'éducation, les écoles, les enseignants, les parents et les élèves.
- **Question au public :** « À main levée : qui pense que le plus grand coût caché des devoirs pèse sur les élèves ? Sur les parents ? Sur les enseignants ? »
- **Note pédagogique :** Notez au tableau les votes pour les cinq acteurs (autorités nationales d'éducation, écoles, enseignants, parents, élèves) avant d'exposer le cadre. Laissez-les visibles jusqu'à la diapositive 16 pour mesurer le passage d'un blâme unique à une lecture systémique.
- **Idée marquante :** Donner du travail est presque gratuit ; vérifier l'apprentissage coûte du temps humain réel.
- **Transition vers la diapositive 02 :** « Avant de citer un seul chiffre, laissez-moi préciser honnêtement ce que cet article affirme et ce qu'il refuse d'affirmer. »

---

### Diapositive 02 : *Comment lire cette prépublication* (`layout: comparison`)
- **Minutage et rythme :** `[00:50–01:55 | Franchise directe, ton conversationnel]`
- **Indication scénique :** `[GESTE GAUCHE : Portée] -> [GESTE DROITE : Guide de lecture]`
- **Texte parlé :**
  > Deux règles guident cet exposé. Premièrement, aucune des 26 propositions de cette prépublication n'est présentée comme une vérité universelle. Chacune est née d'observations tirées de mon propre parcours de vie, ancrées au départ en Türkiye. Le but n'est pas de généraliser mon expérience à la planète, mais d'examiner où ces pistes résonnent ou divergent à l'international, et de susciter des études ancrées dans chaque culture. Deuxièmement, il s'agit d'un travail strictement diagnostique. Aucune recette politique, aucune astuce pédagogique, aucune recommandation logicielle. Si vous ouvrez le manuscrit plus tard, sautez d'abord les formules : **commencez par la Section 14** pour découvrir les constats et l'agenda de recherche, puis consultez les Sections 2 à 13 selon vos besoins.
- **Note pédagogique :** Soulignez deux réflexes scientifiques : (1) la **positionnalité explicite** (déclarer le point d'observation initial au lieu de le déguiser en loi générale) et (2) la discipline du **diagnostic avant la prescription**. Demandez : *« Pourquoi se précipiter vers une solution risque-t-il de déplacer un goulet vers le voisin au lieu de le résorber ? »*
- **Idée marquante :** Commencez par la Section 14 pour lire la carte diagnostique et les questions ouvertes, pas pour chercher une recette miracle.
- **Transition vers la diapositive 03 :** « Ces garde-fous étant posés, affichons un premier chiffre à l'écran. »

---

### Diapositive 03 : *Minutes pour donner. Heures pour vérifier.* (`layout: big_stat`)
- **Minutage et rythme :** `[01:55–03:15 | Montée rythmée]`
- **Indication scénique :** `[CLIC -> RÉVÉLER 4,6 h] [PAUSE 3s pour laisser le chiffre agir]`
- **Texte parlé :**
  > Quatre virgule six heures par semaine. Dans les 27 systèmes de l'OCDE couverts par TALIS 2024, c'est le temps moyen qu'un enseignant de collège à temps plein consacre à la correction, au sein d'une semaine de 41 heures. Faisons maintenant le calcul du scénario de référence depuis mon bureau : cinq classes, vingt élèves chacune, dix questions de test par jour, dix secondes par réponse. Cela donne 50 000 secondes par semaine, soit 13,9 heures : plus du **triple** de la moyenne OCDE. Inversons le calcul : dans un budget de 4,6 heures, 1 000 items quotidiens ne reçoivent que **3,3 secondes chacun**. Quelqu'un absorbe cet écart.
- **Note pédagogique :** Faites effectuer le calcul en direct : $K_{\text{cls}}=5$, $M_{\text{pup}}=20 \Rightarrow N=100$ ; $n=50\text{ items/semaine}$ ; $\tau=10\text{ s} \Rightarrow W=50\,000\text{ s}=13{,}89\text{ h/semaine}$ (166,7 min/jour, soit 52,1 % d'une journée de 8 cours de 40 min). Invitez les participants à tester leurs propres effectifs. Corrigez l'erreur classique : 13,9 h est une **arithmétique de scénario**, pas une moyenne OCDE observée.
- **Idée marquante :** L'écart entre 13,9 h et 4,6 h n'est pas une coquille, mais la tension structurelle de l'école de masse.
- **Transition vers la diapositive 04 :** « Quand la correction ne tient pas en 4,6 heures, où file la pression ? »

---

### Diapositive 04 : *Cinq corps couplés, aucun coupable unique* (`layout: bullet_visual`)
- **Minutage et rythme :** `[03:15–04:45 | Architecture systémique]`
- **Indication scénique :** `[TRACER B1 -> B2 -> B3 -> B4 -> B5 SUR LA FIGURE 1]`
- **Texte parlé :**
  > D'ordinaire, le débat public désigne un seul coupable : les téléphones des jeunes, l'impatience des parents, la fatigue des enseignants, la bureaucratie des écoles ou les examens nationaux. Le cadrage à cinq corps invite à regarder les flèches entre eux. Le **Corps 1** regroupe les institutions responsables de l'éducation nationale : ministères, départements fédéraux ou étatiques, autorités nationales d'éducation. Le **Corps 2** désigne les écoles. Le **Corps 3**, les enseignants. Le **Corps 4**, les parents. Le **Corps 5**, les élèves. À droite figurent quatre boucles d'amplification supposées : R1 goulot de correction, R2 effondrement du retour et IA, R3 transfert aux parents et retour, R4 distorsion d'indicateurs. Et deux freins affaiblis : les hausses salariales seules (D1) et l'interdiction des devoirs (D2). Chaque flèche reste une hypothèse à mesurer.
- **Note pédagogique :** Précisez ce que la métaphore ne prétend pas (Section 3) : il ne s'agit pas de mécanique céleste, ni de pouvoirs égaux, ni d'énergie conservée. Soulignez les horizons temporels décalés : les devoirs tournent en **jours**, les examens en **mois**, les réformes en **années**. Notez que soutien privé et EdTech n'entrent ici que comme chocs externes ($z_t$).
- **Idée marquante :** La tension dure non par mauvaise volonté d'un acteur, mais parce que cinq acteurs rationnels tirent sur le même nœud.
- **Transition vers la diapositive 05 :** « Pour comprendre comment ce nœud se resserre seul, zoomons sur la paire enseignant-élève. »

---

### Diapositive 05 : *Quand le contrôle tombe dans le piège de capacité* (`layout: bullet_visual`)
- **Minutage et rythme :** `[04:45–06:10 | Analytique, rythme clair]`
- **Indication scénique :** `[POINTER LE PANNEAU A, PUIS LA LIGNE POINTILLÉE]`
- **Texte parlé :**
  > Regardez la Figure 2. Le panneau A représente les items de test quotidiens ; le panneau B des travaux écrits plus courts. La ligne verte horizontale proche du bas matérialise le plafond moyen OCDE de 4,6 heures. À seulement 10 secondes par question, la correction absorbe 52,1 % d'une journée de huit cours, soit 3,02 fois la capacité : la vérification faisable tombe à **un tiers** ($\bar q = 0{,}33$). Montez à 60 secondes par réponse écrite et la demande atteint 125 % de la journée entière. Plaçons cela dans notre jeu d'inspection : tant que la capacité suffit, enseignant et élève maintiennent un équilibre par contrôles aléatoires. Dès que la dissuasion requise dépasse le plafond ($\bar q < q^*$), le jeu bascule dans un **piège de capacité** : esquiver devient la réponse rationnelle de l'élève et survoler jusqu'à la limite devient la meilleure réponse de l'enseignant.
- **Note pédagogique :** Présentez les deux équilibres de Nash du Tableau 1 :
  1. **Équilibre mixte sans contrainte ($q^* \le \bar q$) :** $q^* = g / (dF)$, $s^* = k / (dB)$.
  2. **Piège de capacité ($\bar q < q^*$) :** équilibre pur $(s=1, q=\bar q)$ si $dB > k$ (ou $q=0$ si $dB \le k$).
  Rappelez qu'**aucun** paramètre ($g, d, F, k, B$) n'est ajusté à des données de classe. Demandez l'effet de 15 % de perturbations ($\delta = 0{,}15$) sur l'effectif critique $M_{\text{crit}}$ (scénario écrit, $\rho^*=0{,}20$ : passe de 19,2 à 16,3 élèves ; 14,4 à $\delta = 0{,}25$).
- **Idée marquante :** Vérification légère et raccourcis peuvent coexister en piège stable et rationnel, même quand chacun le constate.
- **Transition vers la diapositive 06 :** « Voilà pour la théorie. Essayons maintenant de la mettre à l'épreuve des faits. »

---

### Diapositive 06 : *Ce que montre réellement la recherche publiée* (`layout: section`)
- **Minutage et rythme :** `[06:10–06:45 | Relance nette]`
- **Indication scénique :** `[PAUSE 1s] [AVANCER D'UN PAS]`
- **Texte parlé :**
  > Les modèles affinent les questions ; ils ne les tranchent jamais. Nous avons donc confronté les 26 propositions à une revue de cadrage rapide structurée, mise à jour jusqu'en décembre 2026 : **275 sources stockées**, dont 115 en texte intégral, 95 en résumé uniquement et 65 en métadonnées jamais citées. Dans nos journaux de preuves, **320 citations littérales** sont vérifiées mécaniquement contre les fichiers sources. Nous croisons cela avec des indicateurs nationaux et un échantillon distinct de **18 695 publications publiques** en huit langues.
- **Note pédagogique :** Rappelez l'échelle de preuve **A–D** (A : méta-analyses, recensements, grandes enquêtes ; B : essais randomisés, quasi-expériences, panels longitudinaux ; C : instantanés, sondages syndicaux, documents de travail ; D : presse, réseaux sociaux), la distinction entre revue rapide et PRISMA enregistrée, et la limite de la vérification littérale.
- **Idée marquante :** Une recherche rigoureuse note ses propres preuves et écarte les sources non vérifiées.
- **Transition vers la diapositive 07 :** « Retournons au bureau de l'enseignant : les données m'y ont aussitôt surpris. »

---

### Diapositive 07 : *Correction : intuition vs données* (`layout: comparison`)
- **Minutage et rythme :** `[06:45–08:15 | Confrontation directe aux faits]`
- **Indication scénique :** `[CLIC -> COMPARER COLONNES GAUCHE ET DROITE]`
- **Texte parlé :**
  > Voici ce que j'avais supposé face à ce que rapportent les grandes enquêtes. Dans TALIS 2024 (27 systèmes OCDE), la correction stresse **40,3 %** des enseignants de collège : c'est sérieux, mais *derrière* le travail administratif (**51,7 %**) et les préoccupations des parents (**41,6 %**). La vague 4 anglaise de 2025 confirme l'ordre : administration à **71 %**, comportement 59 %, données 50 %, parents 50 %, préparation 41 %, et correction sixième à **38 %**. Aux États-Unis (Pew 2023), 84 % manquent de temps pour le *cumul* correction, préparation, paperasserie et courriels. Et regardez le Japon : **55,1 heures/semaine** (record TALIS), 62,8 % de stress administratif, stress de correction en hausse (25,3 % à 36,6 %), mais une satisfaction *supérieure* à la moyenne OCDE. Par ailleurs, sur 24 études, l'épuisement émotionnel prédit les intentions de départ ($r^+ = 0{,}41$).
- **Note pédagogique :** Montrez l'honnêteté intellectuelle : les propositions **T1** et **T2** sont classées **contestées**. Citez la baisse du temps de correction en Angleterre entre 2016 et 2019 (8,0 h à 6,3 h au secondaire) et le recul japonais d'environ 4 h/semaine (2018–2024). Mentionnez l'écart de notation (Brimi 2011 : 50 à 96 sur une même copie) vs la corrélation enseignant-test ($r = 0{,}63$ ; Südkamp et al., 2012).
- **Idée marquante :** La correction pèse, mais l'administration et les relations parentales la devancent dans les grandes enquêtes OCDE et anglaises.
- **Transition vers la diapositive 08 :** « Quand l'enseignant ne peut plus tout lire, que se passe-t-il du côté de l'élève ? »

---

### Diapositive 08 : *Effort, délai et IA* (`layout: two_column`)
- **Minutage et rythme :** `[08:15–09:40 | Ton direct et précis]`
- **Indication scénique :** `[GESTE GAUCHE : Effort et retour] -> [GESTE DROITE : IA générative]`
- **Texte parlé :**
  > Sur 170 études (David et al., 2024), l'effort mental paraît réellement pénible, mais le soutien à l'autonomie modifie l'engagement. Le retour aide en moyenne ($d = 0{,}55$ sur 435 méta-analyses), mais **17 % des effets sont négatifs**. Et dans ManyClasses (38 classes universitaires), retarder le retour de quelques jours donne un effet moyen de **0,002**, quasi nul. Le seul délai n'est donc pas une cause universelle, et le récit simple « dopamine contre notes » reste débattu. Puis l'IA générative entre dans la partie. L'usage scolaire de ChatGPT par les adolescents américains a doublé de **13 % en 2023 à 26 % en 2024** ; à l'automne 2025, **59 %** pensaient que leurs pairs trichent avec des chatbots. Dans une expérience de maths auprès de près de 1 000 lycéens, un chatbot libre a dopé l'entraînement (**+48 %**) avant de faire chuter la note d'examen sans outil (**−17 %**).
- **Note pédagogique :** Comparez les devoirs numériques (Yang et al., 2026 : $g = 0{,}309$, plus fort sur les devoirs $0{,}368$ que sur les examens $0{,}253$) et les tuteurs IA encadrés (Bastani et al., 2025 ; Kestin et al., 2025). Reliez aux variables du jeu : l'IA abaisse $c_a$ et $d$, et les détecteurs pénalisent injustement les rédacteurs non natifs (Liang et al., 2023). Notez la faible corrélation téléphone-notes ($r = -0{,}11$ à $-0{,}16$, environ 1 à 3 % de variance).
- **Idée marquante :** L'IA ne casse pas un système sain : elle accélère les failles là où le contrôle est déjà tendu, et les garde-fous décident de l'effet réel.
- **Transition vers la diapositive 09 :** « Si le contrôle faiblit à l'école et que l'IA attend sur l'écran, où glisse la surveillance ? Sur la table de la cuisine, puis vers les autorités nationales. »

---

### Diapositive 09 : *Tables de cuisine et cibles nationales* (`layout: two_column`)
- **Minutage et rythme :** `[09:40–11:10 | Contraste rythmé]`
- **Indication scénique :** `[GESTE GAUCHE : Foyer -> plaintes] -> [GESTE DROITE : Cibles -> soutien privé]`
- **Texte parlé :**
  > Au Royaume-Uni (Parentkind 2024, $n=5\,490$), **70 %** des parents jugent les devoirs utiles, mais **un sur trois** signale des disputes à la maison. En méta-analyse, l'aide parentale directive corrèle *négativement* avec les maths ($r = -0{,}153$). Pourquoi ? **Causalité inverse.** Une étude longitudinale allemande ($n=2\,830$) montre que les élèves en difficulté suscitent *plus* de contrôle ; aux États-Unis, avec effets fixes intra-enfant, le lien disparaît. Et cette tension revient à l'école : selon la presse coréenne sur TALIS 2024, **56,9 %** des enseignants citent les plaintes parentales comme source de stress. Au-dessus, aux États-Unis, **71 %** des districts ont réduit les matières non testées sous NCLB, tout en enregistrant **+0,22 ÉT** en maths en 4e année (lecture nulle). Pendant ce temps, en Corée du Sud, **80,0 %** des élèves suivent un soutien privé (**29,2 billions KRW**). Même l'interdiction française de 1956 ou la Double Réduction chinoise de 2021 se heurtent à la demande des familles.
- **Note pédagogique :** Moment clé pour l'**inférence causale** : opposez corrélations instantanées ($r = -0{,}153$ ; Jiang et al., 2023 ; $r = -0{,}15$ ; Barger et al., 2019) aux suivis longitudinaux (Dumont et al., 2014) et effets fixes (Bodovski et al., 2022). Introduisez la **loi de Goodhart** (Manheim & Garrabrant, 2018) en distinguant la distorsion documentée (Au, 2007 ; Jacob & Levitt, 2003 ; Ofqual, 2014) de l'absence de preuve sur le signal aux investisseurs (`M2`).
- **Idée marquante :** Plafonner les devoirs sans toucher aux examens sélectifs risque de déplacer la tension vers les familles et le soutien privé.
- **Transition vers la diapositive 10 :** « Au-delà des enquêtes et revues, que disent les gens en ligne, et avec quelle prudence lire ces voix ? »

---

### Diapositive 10 : *723 plaintes codées entre 5 corps* (`layout: bullet_visual`)
- **Minutage et rythme :** `[11:10–12:25 | Transparence méthodologique]`
- **Indication scénique :** `[POINTER ENSEIGNANT -> ÉLÈVE -> PARENT -> AUTORITÉS -> ÉCOLE]`
- **Texte parlé :**
  > Nous avons séparé strictement les études publiées sur les réseaux (Reddit `r/Teachers`, TikTok `#teacherquittok`, Sina Weibo, Indischool en Corée) de notre propre corpus : **18 695 publications publiques** en huit langues sur Bluesky (nov. 2024 à oct. 2026) ainsi que Hacker News et Stack Exchange en anglais. Nous avons tiré un échantillon stratifié de **2 328 publications**, codées par un modèle d'IA (Claude Haiku 5.5), dont **419 doublement codées** à l'aveugle par un second modèle (Claude Sonnet 5.5), sans codeur humain. L'accord inter-modèles atteint $\kappa = 0{,}68$ sur la pertinence et $0{,}76$ sur la plainte. Parmi **723 plaintes codées**, les thèmes enseignants dominent à **28,9 %**, élèves **23,2 %**, parents **17,6 %**, autorités nationales **16,7 %** et écoles **16,3 %**. Avertissement majeur : seules les requêtes anglaises nommaient la correction ; lisez ces parts comme du **discours échantillonné**, jamais une prévalence.
- **Note pédagogique :** Soulignez trois limites de niveau D : (1) plateformes auto-sélectionnées excluant Reddit, TikTok, X, Weibo, Zhihu, Naver et YouTube ; (2) **48,8 %** d'énonciateurs codés « autre » ; (3) risque de désaccord des codeurs LLM face à des humains (Dai et al., 2023 : 0,87 tombant à 0,54).
- **Idée marquante :** Des dénominateurs clairs et des réserves franches transforment des données bruitées en contexte exploratoire honnête.
- **Transition vers la diapositive 11 :** « En découpant ces 723 plaintes en types précis, voyez ce que nous avons gardé et ce que nous avons écarté. »

---

### Diapositive 11 : *12 types utilisables (κ ≥ 0,60)* (`layout: bullet_visual`)
- **Minutage et rythme :** `[12:25–13:30 | Rigueur et transparence]`
- **Indication scénique :** `[METTRE EN AVANT LES 5 PREMIÈRES LIGNES PUIS LA NOTE]`
- **Texte parlé :**
  > Seuls **12 codes de plaintes** ont atteint à la fois la fiabilité minimale ($\kappa \ge 0{,}60$) et l'effectif requis ($k \ge 15$ publications). Nous avons volontairement **exclu 10 codes** trop instables ou trop rares, notamment notation défaillante, rotation des réformes, financement, tests nationaux et désengagement parental. Parmi les douze retenus, **école : gestion, discipline, ressources** arrive en tête à **15,1 %** ($k=109$). **Enseignant : charge de correction** et **salaire/statut** font égalité à **7,2 %** chacun ($k=52$). **Élève : IA et copie** atteint **6,5 %** ($k=47$), suivi de **parent : charge transférée à domicile** à **5,7 %**. Là encore, le constat rejoint TALIS : la correction compte, mais elle n'est jamais seule sur le bureau.
- **Note pédagogique :** Notez la nuance de $\kappa = 1{,}00$ sur « Élève : surcharge et temps libre perdu » (39 publications, 5,4 %) : sur des cas positifs rares dans un sous-échantillon limité, un kappa parfait exige prudence. Précisez aussi que « gestion, discipline, ressources » ne confirme pas directement la proposition K2.
- **Idée marquante :** Écarter dix codes fragiles est aussi important que présenter douze codes utilisables.
- **Transition vers la diapositive 12 :** « Découpons maintenant les plaintes Bluesky par langue, en rappelant qu'une langue n'est pas un pays. »

---

### Diapositive 12 : *La part des acteurs change par langue (Bluesky)* (`layout: bullet_visual`)
- **Minutage et rythme :** `[13:30–14:35 | Lecture comparée]`
- **Indication scénique :** `[PARCOURIR : FR -> TR -> DE -> KO -> JA -> ZH -> EN -> NO]`
- **Texte parlé :**
  > En ne gardant que Bluesky, sans les forums tech anglophones, le mélange varie fortement d'une langue à l'autre. Les **enseignants** dominent en français (**43,1 %**, $n=130$), anglais (**41,8 %**, $n=55$), allemand (**35,6 %**, $n=90$) et turc (**25,5 %**, $n=94$, presque à égalité avec les parents à 24,5 % et l'école à 22,3 %). Les **élèves** dominent en chinois (**39,1 %**, $n=69$, majoritairement traditionnel) et en coréen (**29,1 %**, $n=79$). L'**école** domine en japonais (**27,5 %**, $n=69$). Et voici le point décisif : dans les messages isolés, **toute paire d'acteurs n'apparaît ensemble que dans 0 à 13 publications**. Chacun raconte son maillon, presque jamais la boucle entière en 300 caractères.
- **Note pédagogique :** Signalez la règle de prudence pour $k < 10$ (ex. autorités en norvégien à 28,1 %, $k=9$). Rappelez pourquoi langue $\neq$ pays (le chinois traditionnel couvre Taïwan, Hong Kong et la diaspora ; l'anglais traverse de nombreux systèmes).
- **Idée marquante :** Les messages en ligne saisissent des éclats locaux, rarement la chaîne qui relie les cinq corps.
- **Transition vers la diapositive 13 :** « Assemblons toutes les preuves : que reste-t-il des 26 propositions initiales ? »

---

### Diapositive 13 : *Verdicts sur les 26 propositions* (`layout: big_stat`)
- **Minutage et rythme :** `[14:35–15:50 | Pause sobre sur 0 / 26]`
- **Indication scénique :** `[CLIC -> RÉVÉLER 0 / 26] [PAUSE 3s]`
- **Texte parlé :**
  > Zéro sur vingt-six. **Aucune** de mes propositions ne tient intégralement telle quelle, et **aucune** n'est contredite de front. **Onze** sont partiellement étayées : de vraies traces par paires reliant charge, épuisement, raccourcis IA, aide directive, plaintes parentales et pression des tests. **Six** sont contestées (T1, T2, S2, S5, P2, M3) : surestimées face à l'administration, trop simples sur le délai ou la dopamine, ou ambiguës comme NCLB. Et **neuf** restent complètement **non testées** : T3, T4, S4, S6, P1, P6, K1, M1 et X1, la boucle globale d'instabilité. Nous ignorons littéralement si les systèmes réels s'emballent ($r(J) > 1$) ou se figent dans une tension chronique ($r(J) < 1$).
- **Note pédagogique :** Affichez le bilan du Tableau 8 (11 partiellement étayées, 6 contestées, 0 contredite, 9 non testées) et demandez : *« Un score de 0 / 26 révèle-t-il un article faible ou un audit scientifique exigeant ? »* Rappelez les trois explications alternatives de la Section 12 : sous-financement/statut, compétition pour les diplômes, biais de couverture des enquêtes.
- **Idée marquante :** Les sciences de l'éducation mesurent bien les acteurs isolés, et presque pas la boucle à cinq corps.
- **Transition vers la diapositive 14 :** « Voilà exactement pourquoi je vous invitais à lire la Section 14 en premier. Transformons ces neuf vides en agenda. »

---

### Diapositive 14 : *9 zones d'ombre, 5 priorités* (`layout: two_column`)
- **Minutage et rythme :** `[15:50–17:15 | Appel constructif à la recherche]`
- **Indication scénique :** `[GESTE GAUCHE : Champs et indicateurs] -> [GESTE DROITE : Enquêtes]`
- **Texte parlé :**
  > Parce que mes 26 propositions viennent d'observations ancrées en Türkiye, ces neuf zones d'ombre sont une invitation, pas une impasse. La Section 14 propose cinq priorités scientifiques, toujours sans prescription politique ni logicielle. **Premièrement**, cinq champs émergents : science des systèmes multi-corps, économie du coût de vérification, débordements foyer-classe, ethnographie institutionnelle des autorités nationales d'éducation et dissuasion évaluative à l'ère IA. **Deuxièmement**, de nouveaux indicateurs : temps chronométré par item ($\tau$), éviction de la réexplication (T3), erreur de rappel (T4), probabilité d'audit perçue $\hat q$ (S4), friction du soir (P6), écart de notes privé/public (K1), rotation des directives (M1), matrice $J$ et rayon spectral $r(J)$ (X1). **Troisièmement**, cinq énigmes causales ouvertes. **Quatrièmement**, des sous-propositions réfutables testées entre cultures. **Cinquièmement**, des **enquêtes longitudinales synchronisées à cinq acteurs** dans les *mêmes* écoles, couplées à un codage multilingue validé par des humains.
- **Note pédagogique :** **Atelier conseillé (10–15 min) :** confiez un identifiant non testé du Tableau 9 à chaque groupe (`T3, T4, S4, S6, P1, P6, K1, M1, X1`). Demandez (a) un facteur confondant, (b) une protection de confidentialité et (c) quel résultat *réfuterait* la sous-proposition.
- **Idée marquante :** Des enquêtes à acteur unique comme TALIS et PISA rendent les boucles invisibles ; les cohortes liées les rendent testables.
- **Transition vers la diapositive 15 :** « Avant de conclure, posons clairement chaque limite et mon propre conflit d'intérêts. »

---

### Diapositive 15 : *Limites franches* (`layout: quote`)
- **Minutage et rythme :** `[17:15–18:10 | Ralentir | Sincérité directe]`
- **Indication scénique :** `[PAUSE 2s après la lecture de la citation]`
- **Texte parlé :**
  > *« Le travail est donné. Vérifier si un élève l'a réellement accompli et compris a un coût réel en temps humain, et personne n'assume aujourd'hui pleinement ce coût. »*
  >
  > Soyons tout aussi directs sur les limites. C'est une revue rapide (non PRISMA), très orientée vers les données anglophones, américaines et anglaises. Soutien privé et acteurs IA n'entrent que comme chocs externes. Des outils d'IA non-auteurs ont aidé à la recherche, au script et à la rédaction sous ma supervision ; vérifiez toujours les sources primaires. Et je déclare un conflit d'intérêts potentiel : je développe **UnTrap**, une application de suivi des devoirs. C'est précisément pourquoi cet article reste strictement diagnostique.
- **Note pédagogique :** Utilisez cette diapositive comme étude de cas éthique : anonymisation des données publiques (plafond de 5 messages/compte, zéro citation littérale, zéro redistribution brute), prudence sur les drames individuels, transparence sur l'IA non-auteur et déclaration explicite d'intérêt commercial.
- **Idée marquante :** La crédibilité scientifique tient à nommer ses angles morts et ses intérêts avant la critique.
- **Transition vers la diapositive 16 :** « Revenons au tableau de la première diapositive. »

---

### Diapositive 16 : *Lisez la Section 14 d'abord. Testez ensuite les liens.* (`layout: closing`)
- **Minutage et rythme :** `[18:10–19:00 | Calme, contact visuel direct]`
- **Indication scénique :** `[REGARDER LES VOTES DU DÉBUT] [PAUSE 2s] [CONCLURE PROPREMENT]`
- **Texte parlé :**
  > Regardez les votes inscrits au tableau au début. La plupart d'entre nous avons pointé un seul acteur. Le bilan empirique est plus calme, et plus difficile à esquiver : chaque groupe subit la tension, mais aucun ne porte seul la facture de vérification. Si vous retenez une action, que ce soit celle-ci : **ouvrez d'abord la Section 14**, examinez les neuf propositions non testées et vérifiez si ces liens se stabilisent ou s'emballent dans vos propres classes et votre culture. La prépublication (`v2.3.0-preprint`, 22.12.2026), les journaux vérifiés et les figures vectorielles sont ouverts sous CC BY 4.0. Critiquez-la, auditez-la, éprouvez-la et partagez vos résultats. Merci.
- **Note pédagogique :** Refaites le vote d'ouverture (*« Qui assume le coût caché de vérification ? »*) et comparez l'avant/après. Orientez les questions vers le **diagnostic, la mesure et la réplication interculturelle**.

---

## Fiche de vérification rapide (présentateur et formateur)

- **Version / Date / DOI :** `2.3.0-preprint` | `22.12.2026` | `PENDING: DOI` (ne jamais inventer de DOI)
- **Auteur et ORCID :** H.P. Dalkıran | `0009-0003-6925-4893` | `polatdalkiran@gmail.com`
- **Dépôt :** <https://github.com/polatdalkiran/hpd-articles/> (`articles/5-body-problem-in-education/`)
- **Bibliothèque et audit :** 275 sources (`115` texte intégral, `95` résumé seul, `65` métadonnées seules jamais citées) ; `320/320` citations vérifiées littéralement
- **Corpus social principal (niveau D) :** `18 695` publications en 8 langues -> `2 328` échantillonnées -> `1 493` pertinentes -> `903` plaintes -> `723` plaintes codées (`618` Bluesky, `105` Hacker News/Stack Exchange) ; `419` doublement codées ($\kappa = 0{,}68$ pertinence, $\kappa = 0{,}76$ plainte)
- **Bilan des 26 propositions :** `0` étayée intégralement · `11` partiellement étayées · `6` contestées (`T1, T2, S2, S5, P2, M3`) · `0` contredite · `9` non testées (`T3, T4, S4, S6, P1, P6, K1, M1, X1`)
- **Figures intégrées (rendus PNG des SVG FR v2.3.0) :** `fig1-five-body-fr.png`, `fig2-feasibility-fr.png`, `fig3-complaints-by-body-fr.png`, `fig4-complaints-by-type-fr.png`, `fig5-complaints-by-language-fr.png` (stockées dans `docs/keynote/assets/`)
- **Repères hors classe (en cas de question) :** OMS HBSC 2021/22 (44 pays/régions) : 63 % filles / 43 % garçons de 15 ans sous pression scolaire ; Guo et al. (2026, Angleterre, $n=4\,714$) : +1 pt de pression scolaire -> +0,43 pt de symptômes dépressifs et +8 % de risque d'automutilation ; Japon AF2023 : 0,77 % des enseignants en congé pour trouble mental et 3,7 % d'élèves en refus scolaire ; Corée du Sud 2024 : suicide des jeunes 10,9/100 000 (1re cause chez les 9–24 ans) et 90,4 % de 993 enquêtes closes pour maltraitance visant des enseignants classées sans suite (presse) ; Turquie 2024 sondage syndical ($n=4\,345$) : 79 % « pas valorisés », 68,3 % partiraient ; Royaume-Uni 2025 NASUWT ($n=10\,347$) : WEMWBS 39,3 vs norme 50–52, 82 % stress, 88 % manque de sommeil.
