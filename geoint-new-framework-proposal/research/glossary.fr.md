# Glossaire terminologique français (`fr`) — Architecture conceptuelle du géorenseignement en sept volets

Ce glossaire fixe les équivalents académiques et doctrinaux français retenus pour la traduction complète de `article.en.md` vers `article.fr.md`. Conformément au protocole de traduction multilingue, les acronymes internationaux canoniques, les désignations de modèles et les identifiants structurels (`D1`–`D7`, `H1`–`H5`) restent inchangés.

## 1. Concepts centraux du cadre en sept volets

| Terme source (EN) | Équivalent français retenu (FR) | Acronyme / Code conservé | Remarques d'usage |
| :--- | :--- | :--- | :--- |
| Geointelligence / Geospatial Intelligence | Géorenseignement / Renseignement géospatial | `GEOINT` | « Géorenseignement » désigne le champ disciplinaire global proposé par l'auteur ; « renseignement géospatial (GEOINT) » correspond à la terminologie doctrinale (OTAN AAP-06). |
| Geographic Intelligence (Foundational GEOINT) | Renseignement géographique (GEOINT fondamental) | `D1`, Tier 1 / Niveau 1 | Couche de base dédiée aux entités naturelles et artificielles fixes ou semi-statiques. |
| Spatial Intelligence (Dynamic GEOINT) | Renseignement spatial (GEOINT dynamique) | `D2`, Tier 2 / Niveau 2 | Couche intermédiaire dédiée aux acteurs vivants, plateformes mobiles et objets tactiques déplaçables. |
| Target Intelligence (Decision-Grade GEOINT) | Renseignement de ciblage (GEOINT de niveau décisionnel) | `D3`, Tier 3 / Niveau 3 | Couche sommitale d'évaluation multi-sources, de calcul de confiance et d'aide à la décision de commandement. |
| Three-Tier Pyramid & Asymmetric Bidirectional Service | Pyramide à trois niveaux et architecture de service bidirectionnelle asymétrique | `D4` | Flux ascendant ouvert et normalisé (*push*), demande descendante compartimentée et sécurisée (*pull*). |
| Geospatial Artificial Intelligence | Intelligence artificielle géospatiale | `GeoAI`, `D5` | Architecture d'IA multi-modèles et multi-agents explicitement spatialisée. |
| Predictive Geospatial Intelligence | Renseignement géospatial prédictif | `Predictive GEOINT`, `D6` | Discipline prospective en boucle fermée couplant GeoAI et modèles déterministes. |
| Counter-Geospatial Intelligence | Contre-renseignement géospatial | `Counter-GEOINT`, `D7` | Discipline de protection et de contre-déception face aux menaces physiques, numériques, électromagnétiques et OSINT. |

## 2. Architecture MoE, modèles de vision et fondements ontologiques

| Terme source (EN) | Équivalent français retenu (FR) | Acronyme / Code conservé | Remarques d'usage |
| :--- | :--- | :--- | :--- |
| Geospatial-Aware VLLM MoE (`GAVLLM / GSLM / GNLM`) | Modèle de vision-langage sensible au contexte géospatial en mélange d'experts (`GAVLLM / GSLM / GNLM`) | `GAVLLM`, `GSLM`, `GNLM`, `MoE` | `GAVLLM` (cloud stratégique), `GSLM` (périphérie tactique / combattant débarqué), `GNLM` (nœuds capteurs embarqués à très faible SWaP). |
| Sentinel Expert | Expert Sentinelle | `GAVLLM-S (Sentinel)` | Expert MoE dédié au contrôle d'intégrité intermodal du contre-renseignement géospatial (`D7`). |
| Deterministic Geodetic Kernel | Noyau géodésique déterministe | — | Moteur mathématique vérifiant les référentiels géodésiques, les projections et la physique du terrain. |
| Foundation Data | Données fondamentales (*Foundation Data*) | — | Couche de référence statique et semi-statique produite au Niveau 1. |
| Ontology (TBox: Terminological Box) | Ontologie (TBox : boîte terminologique) | `TBox`, `OWL`, `RDF`, `RDFS`, `SPARQL`, `SHACL` | Spécification formelle et axiomatique des concepts, propriétés et relations typées du domaine. |
| Knowledge Graph (ABox: Assertional Box) | Graphe de connaissances (ABox : boîte assertionnelle) | `ABox` | Instanciation de l'ontologie sur des entités observées, horodatées et géoréférencées avec traçabilité. |
| Open-World Assumption | Hypothèse du monde ouvert | `OWA` | Un fait non énoncé est considéré comme *inconnu* et non comme *faux*. |
| Closed-World Assumption | Hypothèse du monde fermé | `CWA` | Toute donnée absente d'une table ou d'un schéma est réputée *fausse*. |
| Neuro-symbolic AI | Intelligence artificielle neuro-symbolique / IA neuro-symbolique | — | Couplage de la perception neuronale et du raisonnement symbolique sous contraintes ontologiques. |
| Geospatial-aware vision models | Modèles de vision sensibles au contexte géospatial | — | Modèles de vision par ordinateur et VLM ancrés dans la géométrie géodésique et la physique du terrain. |

## 3. Analogies, matrices, menaces et doctrine opérationnelle

| Terme source (EN) | Équivalent français retenu (FR) | Acronyme / Code conservé | Remarques d'usage |
| :--- | :--- | :--- | :--- |
| Chessboard Analogy | Analogie de l'échiquier | — | Principe d'antériorité ontologique du plateau (données fondamentales) sur les pièces (acteurs mobiles). |
| Geointelligence Spectrum | Spectre du géorenseignement | — | Continuum en quatre questions reliant passé fondamental, présent dynamique, point de décision et anticipation. |
| Decision Point | Point de décision | — | Jalon formel du Niveau 3 reliant le suivi en temps réel au choix responsable d'options d'action. |
| Definition Coverage Matrix | Matrice de couverture des définitions | — | Grille comparative à onze dimensions croisant le cadre proposé et six corpus doctrinaux ou normatifs. |
| Geospatial jamming | Brouillage géospatial | `PNT`, `GNSS`, `SAR`, `EO/IR`, `GMTI` | Déni ou manipulation localisée des signaux PNT, radar, électro-optiques ou de liaison satellitaire sur des coordonnées définies. |
| Deepfake geography | Géographie hypertruquée (*deepfake geography*) | — | Imagerie satellitaire ou orthophotos synthétiques ou falsifiées visant à corrompre les pipelines GEOINT. |
| OSINT bot poisoning | Empoisonnement des robots de collecte OSINT | `OSINT` | Injection coordonnée d'images synthétiques ou de géolocalisations falsifiées sur les réseaux sociaux. |
| Activity-Based Intelligence | Renseignement fondé sur l'activité | `ABI`, `OBP`, `SOM` | Méthodologie analytique centrée sur les activités, transactions et changements liés aux entités. |
| Collateral Damage Estimation | Estimation des dommages collatéraux | `CDE`, `JTL`, `RTL`, `NSL`, `DMPI`, `LOAC/IHL` | Évaluation juridique et opérationnelle préalable à l'engagement d'une cible. |

## 4. Sigles et désignations conservés à l'identique

`GEOINT`, `GeoAI`, `GAVLLM`, `GSLM`, `GNLM`, `GAVLLM-S (Sentinel)`, `D1`–`D7`, `H1`–`H5`, `TBox`, `ABox`, `OWA`, `CWA`, `OGC`, `ISO/TC 211`, `UN-GGIM`, `IHO`, `GGRF`, `ABI`, `OBP`, `SOM`, `JTL`, `RTL`, `NSL`, `CDE`, `DMPI`, `RACI`, `SWaP`, `DDIL`, `LOAC/IHL`, `PNT`, `SAR`, `EO/IR`, `GMTI`, `IMINT`, `SIGINT`, `HUMINT`, `OSINT`, `ConvLSTM`, `ViT`, `CNN`, `ViEWS`, `PRIO-GRID`.
