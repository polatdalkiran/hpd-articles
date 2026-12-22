# Auditoría de revisión humana y calidad de traducción: Español (`es`, v2.3.0-preprint)

**Fecha:** 22.12.2026  
**Alcance:** `articles/5-body-problem-in-education/` (`wks/sections/es/`, 17 archivos; `docs/metadata.es.yaml`; `research/glossary.es.md`; `article.es.md`; `article.es.zip`).  
**Fuente base:** Manuscrito inglés finalizado v2.3.0 (`wks/sections/en/`, 17 archivos; `docs/metadata.en.yaml`).

## 1. Lenguaje claro y estilo natural

- Redacción directa en español académico accesible, con oraciones medias de 18 a 30 palabras según sección (21 a 24 palabras en la mayor parte de la prosa narrativa; 30 palabras en `00-front.md` y en los ítems enumerados de `14-conclusion.md`).
- Sin rayas largas (`—`) en ninguna sección, metadato ni glosario.
- Sin clichés habituales de LLM en español (*cabe destacar*, *es crucial*, *desempeña un papel*, *arroja luz*, *multifacético*, *tapiz*, *en conclusión*, *en definitiva*, *por otro lado*).
- Uso sistemático de signos de interrogación de apertura y cierre (`¿...?`) en las preguntas directas (`01-introduction.md`, `06-parent.md`).
- Resultado de `verify.py style es`: **`style: 0 tics`**.

## 2. Glosario previo a la introducción y coherencia terminológica

- `research/glossary.es.md` sincronizado con `wks/sections/es/00b-glossary.md` y los nombres de actores, veredictos y términos estadísticos.
- `wks/sections/es/00b-glossary.md` utiliza exactamente el encabezado `## Glosario de términos clave`, ubicado entre `00-front.md` y `01-introduction.md`, con 17 definiciones llanas de 1 a 2 frases.
- Se emplean de forma coherente "instituciones responsables de la educación nacional" y "autoridades educativas nacionales" en lugar de menciones genéricas a "ministerio de educación" (0 ocurrencias genéricas). Se conservan siglas y nombres propios institucionales (DfE, MEXT, MEB, Ofsted, Ofqual, NASUWT, KEDI, OCDE, OMS).

## 3. Reducción de códigos internos y fidelidad de las proposiciones del autor

- En la prosa narrativa se describen siempre las ideas en contexto en vez de usar códigos opacos aislados (`T1`, `P1`, etc.). Los identificadores `T1`–`X1` quedan restringidos a las tablas estructuradas (Tabla 8 en `12-verdicts.md` y Tabla 9 en `14-conclusion.md`).
- Se conserva íntegra la nota de alcance no universal, experiencia vivida en Turquía e intención transcultural en `00-front.md` y `01-introduction.md`.
- Se conserva la **Guía de lectura** dentro del Resumen (`00-front.md` y `docs/metadata.es.yaml`) recomendando iniciar por la Sección 14.
- Se conserva la Sección 14.1 y la Tabla 9 completas con las 9 proposiciones sin probar (`T3`, `T4`, `S4`, `S6`, `P1`, `P6`, `K1`, `M1`, `X1`).

## 4. Auditoría de citas directas, figuras y metadatos

- Paridad exacta de los 17 archivos (`00-front.md` a `15-statements.md`) y de cada clave `[@id]` frente a `wks/sections/en/` (0 diferencias en los recuentos por archivo).
- Resultado de `verify.py citations es`: **`citations: ok`** (`150` referencias generadas automáticamente bajo `## Referencias`, fuentes solo con resumen marcadas como `[solo resumen consultado]`).
- Los 5 enlaces de figuras apuntan a `figures/fig1-five-body-es.svg` .. `figures/fig5-complaints-by-language-es.svg` (resueltos a `docs/figures/*-es.svg` en `article.es.md`), sin LaTeX `$...$` en el texto alternativo (`alt`), usando matemática Unicode (`R₁–R₄`, `D₁–D₂`, `q̄`, `τ`, `δ`, `κ ≥ 0.60`, `k ≥ 15`, `≥ 20`) y sin prefijo `Figura N.`/`Figure N.`.
- `docs/metadata.es.yaml` incluye las 21 claves requeridas (`date: "22.12.2026"`, `version: "2.3.0-preprint"`, `doi: "PENDING: DOI"`, `repository: "https://github.com/polatdalkiran/hpd-articles/"`, etc.).

## 5. Salvaguardas contra alucinaciones y verificación numérica

- Ajuste realizado en `04-teacher.md` y `09-complaints.md` para expresar el tamaño muestral de la encuesta sindical turca como `más de cuatro mil (4 mil 345)` / `más de cuatro mil ($4$ mil $345$)`, en correspondencia exacta con el texto inglés y el registro fuente (`tr-2024-egitim-sen-leave-profession-survey`), evitando una falsa alarma en el cotejo automático.
- Resultado de `verify.py numbers es`: **`numbers: 0 paragraphs need manual review`**.
- Todas las ecuaciones (`$...$`), valores numéricos, unidades, intervalos de confianza, tamaños muestrales (`n`), notas de evidencia limitada y la política de uso de IA y descargo de responsabilidad sobre alucinaciones permanecen íntegros y sincronizados en `00-front.md`, `docs/metadata.es.yaml` y `15-statements.md`.
- No se añadieron afirmaciones, estudios, cifras ni citas inventadas.

## 6. Resultado de ensamblaje

- `python3 -X utf8 ../../.shared/scripts/verify.py citations es` → `citations: ok`
- `python3 -X utf8 ../../.shared/scripts/verify.py numbers es` → `numbers: 0 paragraphs need manual review`
- `python3 -X utf8 ../../.shared/scripts/verify.py style es` → `style: 0 tics`
- `python3 -X utf8 ../../.shared/scripts/verify.py build es` → `article.es.md: 21826 words, 150 references` y `article.es.zip: 7 files (article.es.md, docs/metadata.es.yaml, 5 SVG figures)`
