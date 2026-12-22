---
title: "El problema de los cinco cuerpos en la escolarización: prompts visuales escena por escena para video con IA"
author: "H.P. Dalkıran"
date: "22.12.2026"
version: "2.3.0-preprint"
license: "Creative Commons Attribution 4.0 International (CC BY 4.0)"
source_article: "https://github.com/polatdalkiran/hpd-articles/ (articles/5-body-problem-in-education/article.es.md)"
source_doi: "PENDING: DOI"
generator_agent: "yt-video-architect"
---

# El problema de los cinco cuerpos en la escolarización: guía de prompts visuales escena por escena

> **Recurso de producción emparejado (`yt-video-architect` | v2.3.0-preprint | `22.12.2026`):** Mapeado **1:1** (`S01`–`S18`, `0:00–11:30`) con [script.es.md](script.es.md). Basado estrictamente en la preimpresión finalizada (`article.es.md`, `docs/metadata.es.yaml`). Sin DOI inventados; enfoque estrictamente diagnóstico (sin recetas de política, enseñanza ni software; proposiciones no universales originadas en Turquía; conflicto declarado con UnTrap).
> **Repositorio fuente:** [hpd-articles / 5-body-problem-in-education](https://github.com/polatdalkiran/hpd-articles/) (`DOI: PENDING: DOI`) | **Relación de aspecto:** `16:9` (4K / 24fps)

## Biblia maestra de estilo visual
- **Estética:** Cine documental científico (cinematografía macro táctil combinada con gráficos explicativos limpios de precisión vectorial).
- **Paleta de color:** Pizarra profunda `#0F172A` (fondos y vacíos de estudio), tiza nítida `#F8FAFC` (texto primario y métricas neutras), azul señal `#2563EB` (diagramas estructurales y datos empíricos), ámbar `#D97706` (cuellos de botella, estrés y alertas de tensión) y acero suave `#64748B` (rejillas secundarias y salvedades).
- **Iluminación:** Luz direccional cálida de tungsteno para escenas humanas y de escritorio (íntima, ligeramente cansada) frente a iluminación fría de borde color pizarra para escenas abstractas de modelo, encuestas e instituciones.
- **Tipografía superpuesta:** Sans-serif geométrica de alto contraste (estética Inter / IBM Plex Sans), rótulos mínimos (`<= 6 palabras` por superposición, añadidos en posproducción o integrados sobre SVG verificados).
- **Prompt negativo global:** `blurry text, garbled letters, watermarks, stock logos, distorted fingers, extra limbs, neon cyberpunk clutter, handheld shake, cartoon caricatures, brand logos`.

---

## Tabla maestra de planos con código de tiempo

| ID de escena | Tiempo | Ancla de narración | Tipo de plano | Superposición / Diagrama en pantalla |
|---|---|---|---|---|
| `S01` | `0:00–0:18` | "Asignar diez preguntas de tarea toma minutos..." | Texto a video (T2V) | `13.9 HRS` vs `4.6 HRS` |
| `S02` | `0:18–0:36` | "¿Adónde se van las otras nueve horas?" | Gráfico en movimiento / I2V | `5 CUERPOS` (pentágono de 5 nodos) |
| `S03` | `0:36–1:10` | "Fragmentos de esta presión asoman en..." | Pantalla dividida T2V | `84% DOCENTES EE. UU. · 63% CHICAS` |
| `S04` | `1:10–1:42` | "Antes de avanzar, tres reglas honestas..." | Gráfico en movimiento | `TURQUÍA · EMPIECE EN SEC. 14` |
| `S05` | `1:42–2:22` | "Hagamos el cálculo base del autor..." | I2V + gráfico | [`fig2-feasibility-es.svg`](../figures/fig2-feasibility-es.svg) · `3.3 s/ÍTEM` |
| `S06` | `2:22–2:58` | "Aquí aparece la primera sorpresa..." | Gráfico en movimiento | `ADMIN. 51.7% · CORRECCIÓN 40.3%` |
| `S07` | `2:58–3:30` | "Miren cómo la cultura dobla la regla..." | T2V + superposición | `JAPÓN: 55.1 HRS · 25.3→36.6%` |
| `S08` | `3:30–4:06` | "En la Sección 3, el artículo modela..." | Gráfico en movimiento | `TRAMPA DE CAPACIDAD (q̄ < q*)` |
| `S09` | `4:06–4:40` | "¿No mata siempre la demora a la motivación?" | Gráfico en movimiento | `17% NEGATIVA · DEMORA = 0.002` |
| `S10` | `4:40–5:12` | "Luego entró la IA generativa al juego..." | T2V + gráfico partido | `+48% PRÁCTICA · −17% EXAMEN` |
| `S11` | `5:12–5:52` | "Si mira por encima los metaanálisis..." | T2V + gráfico | `DIFICULTAD ↔ CONTROL (−0.153)` |
| `S12` | `5:52–6:28` | "Por eso las reglas simples no cierran..." | Mapa animado + T2V | `FR 1956 · CN 2021 · KR 80.0%` |
| `S13` | `6:28–7:18` | "Ahora subamos hasta las instituciones..." | Gráfico en movimiento | `LEY DE GOODHART · 71% RECORTÓ` |
| `S14` | `7:18–8:00` | "Junte los cinco cuerpos y aparece..." | I2V + gráfico | [`fig1-five-body-es.svg`](../figures/fig1-five-body-es.svg) · `SIN AJUSTAR` |
| `S15` | `8:00–9:00` | "Para mantener la evidencia limpia..." | I2V + gráfico | [`fig3`](../figures/fig3-complaints-by-body-es.svg) / [`fig4`](../figures/fig4-complaints-by-type-es.svg) / [`fig5`](../figures/fig5-complaints-by-language-es.svg) |
| `S16` | `9:00–9:40` | "¿Cómo salieron las 26 proposiciones?" | Gráfico en movimiento | Marcador `0 / 11 / 6 / 0 / 9` |
| `S17` | `9:40–10:12` | "Conviene desconfiar justo donde..." | T2V + lista mínima | `ALCANCE RÁPIDO · 115 TEXTO COMP.` |
| `S18` | `10:12–11:30` | "Eso nos devuelve a la Sección 14..." | Gráfico + T2V | `AGENDA SEC. 14 · DOI: PENDING` |

---

## Prompts de video IA escena por escena

*Nota: los prompts listos para copiar se mantienen en inglés porque los generadores de video actuales responden con mayor fidelidad visual al inglés; toda dirección editorial y rótulo en pantalla está localizada al español.*

### `S01` | `0:00–0:18`: La paradoja aritmética en un solo escritorio
- **Ancla de narración:** `"Asignar diez preguntas de tarea toma minutos. Revisarlas con cuidado para cien estudiantes exige casi catorce horas por semana."`
- **Cámara y lente:** Lente macro 50mm, dolly lento en ángulo bajo de 20 grados, poca profundidad de campo sobre el borde de la pila frontal.
- **Luz y color:** Lámpara cálida de tungsteno (`3200K`) con sombras largas sobre tablero oscuro (`#0F172A`) y leve contorno frío azul.
- **Metáfora visual:** Cinco pilas ordenadas de 20 cuadernos (100 estudiantes), cronómetro de acero y un único bolígrafo rojo.
- **Movimiento y animación:** Durante 6 a 8 segundos cae la quinta pila con peso físico real mientras en posproducción una barra ámbar (`13.9 HRS`) supera a una blanca fija (`4.6 HRS`).
- **Rótulos en pantalla:** Posproducción: `13.9 HRS` (ámbar `#D97706`) frente a `4.6 HRS` (tiza `#F8FAFC`).
- **Prompt de video listo para copiar:**
  > Cinematic documentary macro shot, 16:9 4K 24fps, 50mm lens, slow low-angle push-in toward a dark oak teacher's desk set against a deep slate studio background (#0F172A). Five neat stacks of twenty paper school exercise books sit beneath a warm directional tungsten desk lamp, long shadows stretching across the wood, faint dust motes suspended in air. A hand sets the final stack down with crisp physical weight beside a brushed-metal analog stopwatch and a single red pen. High contrast, shallow depth of field, subtle film grain, calm authoritative science-documentary mood, clean negative space on the right third for graphics. No text, no letters, no logos, no watermarks.

### `S02` | `0:18–0:36`: El bucle de curiosidad de los cinco cuerpos
- **Ancla de narración:** `"¿Adónde se van las otras nueve horas? No desaparecen."`
- **Cámara y lente:** Cámara ortográfica virtual que retrocede hacia arriba desde el escritorio hacia un plano geométrico oscuro.
- **Luz y color:** Lienzo `#0F172A` iluminado con filamentos `#F8FAFC`, azul señal `#2563EB` y ámbar `#D97706`.
- **Metáfora visual:** Cinco nodos translúcidos dispuestos en pentágono unidos por hilos finos de energía.
- **Movimiento y animación:** Un pulso ámbar sale del nodo inferior y se reparte en ondas hacia los otros cuatro nodos sin estabilizarse durante 6 segundos.
- **Rótulos en pantalla:** `AUTORIDADES NACIONALES`, `ESCUELAS`, `PROFESORADO`, `FAMILIAS`, `ALUMNADO`.
- **Prompt de video listo para copiar:**
  > Minimalist scientific motion-graphic cinema, 16:9 4K 24fps, smooth overhead pull-back into a deep slate void (#0F172A). Five translucent geometric circular nodes arrange themselves in a clean balanced pentagon connected by razor-thin frosted glass filaments. Warm amber light pulses (#D97706) travel rapidly from one node around the perimeter to the others in looping waves against cool signal-blue rim glows (#2563EB). Crisp studio architectural aesthetic, ultra-clean vector depth, subtle parallax, no clutter, generous margins. No text, no gibberish letters, no neon glow overload, no watermarks.

### `S03` | `0:36–1:10`: Tensión real y señales de encuestas
- **Ancla de narración:** `"Fragmentos de esta presión asoman en grandes encuestas."`
- **Cámara y lente:** Lentes documentales de 35mm en tríptico vertical fijo.
- **Luz y color:** Lámpara cálida docente (izquierda), luz azul de pantalla adolescente (centro), luz de cocina padre/madre e hijo (derecha).
- **Metáfora visual:** Tres escenas aisladas en simultáneo que se congelan en el corte de patrón.
- **Movimiento y animación:** Micro-movimientos humanos naturales pasando a quietud monocromática para que destaquen los rótulos numéricos.
- **Rótulos en pantalla:** `84% DOCENTES EE. UU.` · `63% CHICAS / 43% CHICOS` · `TIMSS d = 0.186`.
- **Prompt de video listo para copiar:**
  > Crisp three-panel documentary cinema split-screen, 16:9 4K 24fps, 35mm lenses, locked tripod shots with shallow depth of field. Left panel: exhausted teacher grading stacked notebooks at night under warm tungsten light. Center panel: teenager sitting at a bedroom desk illuminated by cool blue laptop and phone light. Right panel: weary parent in business casual clothes leaning beside a child over a worksheet at a kitchen table under soft overhead lighting. Naturalistic unposed human expressions, subtle film grain, cohesive slate-and-amber color grade, smooth slow micro-motion transitioning into crisp stillness. No text, no readable words, no logos, no extra limbs.

### `S04` | `1:10–1:42`: Alcance, posición del autor y guía de lectura
- **Ancla de narración:** `"Antes de avanzar, tres reglas honestas de la versión 2.3.0-preprint..."`
- **Cámara y lente:** Toma cenital ortográfica con suave deslizamiento lateral sobre superficie mate `#0F172A`.
- **Luz y color:** Luz difusa neutra sobre papel `#F8FAFC` con marcador ámbar `#D97706`.
- **Metáfora visual:** Manuscrito impreso cuyas páginas iniciales se apartan con calma para abrir directo en la sección final marcada.
- **Movimiento y animación:** Mano serena pasa el bloque frontal hacia la derecha dejando a la vista la pestaña ámbar final.
- **Rótulos en pantalla:** `v2.3.0-preprint · 22.12.2026`, `ORIGEN EN TURQUÍA · NO UNIVERSAL`, `SOLO DIAGNÓSTICO`, `EMPIECE EN SECCIÓN 14`.
- **Prompt de video listo para copiar:**
  > Minimalist overhead documentary studio shot, 16:9 4K 24fps, smooth lateral glide above a deep matte slate surface (#0F172A). A neatly bound white academic preprint lies flat; a single crisp amber fabric bookmark rests cleanly near the back pages. A calm hand turns the front stack cleanly aside, landing straight on the bookmarked final section with minimalist printed blocks out of focus. Clean diffused museum lighting, architectural geometry, quiet analytical tone, generous empty space for graphic labels. No legible text, no logos, no watermarks.

### `S05` | `1:42–2:22`: La aritmética del tiempo de revisión (`fig2`)
- **Ancla de narración:** `"Hagamos el cálculo base del autor: pura aritmética, no una media nacional medida."`
- **Cámara y lente:** Lienzo digital frontal con sutil acercamiento 2.5D a las curvas de umbral.
- **Luz y color:** Fondo `#0F172A`, ejes `#F8FAFC`, zona factible azul `#2563EB`, sobrecarga ámbar `#D97706`.
- **Metáfora visual:** Reconstrucción animada de [`../figures/fig2-feasibility-es.svg`](../figures/fig2-feasibility-es.svg) y cronómetro saltando de `10 s` a `3.3 s/ítem`.
- **Movimiento y animación:** Las barras suben, cruzan el techo punteado `C = 4.6 HRS` y cambian de azul a ámbar al llegar a `3.02`.
- **Rótulos en pantalla:** `u = 3.02`, `q̄ = 0.33`, `3.3 s/ÍTEM`, `400 MIN/DÍA (ENSAYO 60s)`.
- **Prompt de video listo para copiar:**
  > Ultra-clean kinetic data-visualization canvas, 16:9 4K 24fps, flat architectural motion graphics on a deep slate background (#0F172A). Crisp thin gridlines in muted steel draw outward smoothly; a sleek horizontal dashed threshold line illuminates in crisp chalk. Translucent vertical bars in signal blue (#2563EB) rise steadily, cross the ceiling line, and shift to muted amber (#D97706) to illustrate overload at three times capacity. Smooth easing curves, zero visual clutter, science-channel editorial style. No random text, no distorted numbers, no watermarks.

### `S06` | `2:22–2:58`: Qué miden realmente las encuestas
- **Ancla de narración:** `"Aquí aparece la primera sorpresa. Al probar la afirmación de que corregir es el mayor problema docente..."`
- **Cámara y lente:** Barrido ortográfico horizontal seguido de corte macro 65mm a una hoja de ensayo.
- **Luz y color:** Lienzo `#0F172A` con barras `#F8FAFC`, `#2563EB` y `#D97706`; corte breve con luz cálida de escritorio.
- **Metáfora visual:** Barras comparativas (`TALIS 2024 OCDE` e `Inglaterra oleada 4 2025`) y bolígrafo rojo recorriendo un rango amplio de `50` a `96`.
- **Movimiento y animación:** Las barras crecen de izquierda a derecha; corte ágil al bolígrafo deslizándose sobre la hoja.
- **Rótulos en pantalla:** `ADMIN. 51.7% · FAMILIAS 41.6% · CORRECCIÓN 40.3%`, `INGLATERRA: 38% (6.º/6)`, `MISMO ENSAYO: 50 A 96`.
- **Prompt de video listo para copiar:**
  > Clean documentary data-graphic and macro cut, 16:9 4K 24fps. First half: sleek minimalist horizontal bar chart rising smoothly across a matte deep-slate canvas (#0F172A), top bars in cool chalk and signal blue, lower highlighted bar in warm amber. Smooth transition cut to a 65mm macro close-up of a crisp sheet of lined paper under soft warm desk lighting as an unmarked red pen sweeps slowly from left to right indicating a wide score gap. Refined editorial pacing, subtle depth of field, no clutter. No legible words, no watermarks, no stock logos.

### `S07` | `2:58–3:30`: La paradoja japonesa y el abandono docente
- **Ancla de narración:** `"Miren cómo la cultura dobla la regla. Japón registra la jornada más larga..."`
- **Cámara y lente:** Plano amplio arquitectónico de 28mm en desplazamiento lateral lento frente a una escuela japonesa al anochecer.
- **Luz y color:** Cielo índigo `#0F172A` contrastando con ventanas escolares encendidas en tono cálido `#D97706`.
- **Metáfora visual:** Escuela aún iluminada al caer la noche con espacio limpio en el cielo para contadores divergentes.
- **Movimiento y animación:** Deslizamiento lateral calmado y aparición sutil de las cifras en el margen izquierdo.
- **Rótulos en pantalla:** `JAPÓN: 55.1 HRS/SEM`, `ESTRÉS: 25.3% → 36.6%`, `AGOTAMIENTO → RENUNCIA r = 0.41`.
- **Prompt de video listo para copiar:**
  > Architectural documentary wide shot, 16:9 4K 24fps, 28mm lens, smooth slow lateral slider shot of a clean modern Japanese public school building at dusk under a deep twilight slate-blue sky. Multiple neat rows of classroom windows glow warmly against the fading blue evening while the quiet courtyard below rests in stillness. Natural atmospheric mist, sharp architectural lines, balanced negative sky space on the left for graphic overlays, contemplative Veritasium-style cinematography. No text, no signs, no logos, no pedestrians staring at camera.

### `S08` | `3:30–4:06`: El juego de inspección y la trampa de capacidad
- **Ancla de narración:** `"En la Sección 3, el artículo modela una tarea individual como un clásico juego de inspección."`
- **Cámara y lente:** Vista isométrica 3D limpia inclinando hacia una matriz plana 2×2.
- **Luz y color:** Cristal pizarra mate `#0F172A`, fichas en azul señal `#2563EB` y ámbar `#D97706`.
- **Metáfora visual:** Dos fichas sobre rieles se detienen cuando una barrera de vidrio esmerilado fija el techo de capacidad `q̄`.
- **Movimiento y animación:** Oscilación breve de equilibrio seguida de bloqueo limpio en la esquina de la trampa de capacidad.
- **Rótulos en pantalla:** `ESFUERZO / ATAJO × REVISAR / OMITIR`, `TRAMPA: q̄ < q*`, `(ATAJO = 1, REVISIÓN = q̄)`.
- **Prompt de video listo para copiar:**
  > Sleek architectural 3D studio animation, 16:9 4K 24fps, slow overhead tilt settling onto a dark matte slate glass board carved into a clean 2x2 geometric matrix. Two minimalist glowing tokens (one signal blue #2563EB, one warm amber #D97706) move rhythmically along slim tracks until a clear frosted-glass wall slides in to cap one track, locking the amber token firmly into one corner cell. Crisp soft studio reflections, understated physics-museum elegance, shallow depth of field. No text, no numbers, no watermarks.

### `S09` | `4:06–4:40`: Demoras, dopamina y evidencia sorprendente
- **Ancla de narración:** `"¿No mata siempre la demora a la motivación? Es más complejo."`
- **Cámara y lente:** Seguimiento horizontal limpio sobre una curva hiperbólica descendente.
- **Luz y color:** Fondo `#0F172A`, curva `#F8FAFC`, centro `#2563EB`, cola negativa ámbar `#D97706` (`17%`).
- **Metáfora visual:** La curva hiperbólica se transforma en una campana de distribución con el 17% izquierdo sombreado en ámbar.
- **Movimiento y animación:** Transición suave y precisa con amplio margen para superponer cifras.
- **Rótulos en pantalla:** `RETROALIMENTACIÓN d = 0.55 · 17% NEG.`, `DEMORA: 0.002`, `TAREA DIGITAL g = 0.309`, `MÓVILES: 1%–3% VAR`.
- **Prompt de video listo para copiar:**
  > Refined science-explainer motion graphic, 16:9 4K 24fps, deep matte slate background (#0F172A). A thin crisp chalk-white curve slopes gently downward across a minimal grid, then smoothly morphs into a sleek translucent distribution bell curve where the left seventeen-percent tail fills softly in muted amber (#D97706) while the center stays signal blue (#2563EB). Calm precision easing, museum-grade scientific visualization, ample negative space, zero clutter. No text, no letters, no garbled axes, no watermarks.

### `S10` | `4:40–5:12`: La máquina en el trato
- **Ancla de narración:** `"Luego entró la IA generativa al juego. En el modelo de inspección, la IA derrumba el costo..."`
- **Cámara y lente:** Plano sobre el hombro 50mm junto al portátil y corte seco cenital a una hoja de examen en blanco.
- **Luz y color:** Brillo frío azul (`#2563EB`) cortando abruptamente a luz neutra de aula.
- **Metáfora visual:** Líneas abstractas de texto corriendo sin esfuerzo frente a un lápiz inmóvil sobre un examen impreso.
- **Movimiento y animación:** Desplazamiento ágil de luz en pantalla durante 3 segundos seguido de quietud total en papel.
- **Rótulos en pantalla:** `CHATGPT ADOLESCENTES: 13% → 26%`, `59% CREE TRAMPA`, `+48% PRÁCTICA` vs `−17% EXAMEN`.
- **Prompt de video listo para copiar:**
  > Cinematic contrast diptych transitioning by crisp cut, 16:9 4K 24fps, 50mm lens. Opening: moody over-the-shoulder shot of a teenage student's hands resting beside a sleek laptop glowing softly cool blue (#2563EB) in a dim bedroom, blurred abstract text lines streaming effortlessly up the display. Clean abrupt cut to an overhead stark shot of a bare wooden school desk with a single blank printed exam page and an unmoving wooden pencil under cool overhead daylight. Sharp emotional shift, minimal aesthetic, natural film grain. No readable words, no brand logos, no distorted hands.

### `S11` | `5:12–5:52`: Causalidad inversa en casa
- **Ancla de narración:** `"Si mira por encima los metaanálisis, la ayuda parental con las tareas parece dañina."`
- **Cámara y lente:** Lente 35mm en travellng lento lateral frente a una mesa de cocina iluminada cálidamente.
- **Luz y color:** Luz colgante doméstica (`3000K`) frente al tono frío vespertino fuera de la ventana.
- **Metáfora visual:** Padre o madre inclinándose con tensión sobre el cuaderno de matemáticas mientras el niño se encoge levemente.
- **Movimiento y animación:** Pausa suave en el giro de causalidad cuando la flecha superpuesta invierte su dirección.
- **Rótulos en pantalla:** `AYUDA r = −0.15`, `CONTROL −0.153 vs AUTONOMÍA +0.133`, `RU: 70% ÚTIL · 1 DE 3 DISCUTE`.
- **Prompt de video listo para copiar:**
  > Naturalistic documentary cinema shot, 16:9 4K 24fps, 35mm lens, slow horizontal dolly across a quiet family kitchen table at night. Under a warm hanging pendant lamp, a parent in casual evening clothes leans closely over a child's open math notebook pointing carefully while the child rests their chin on their hand looking stressed and stuck. Rich realistic wood textures, evening glass reflections, empathetic grounded tone without melodrama, clean negative wall space on the upper third for simple vector arrows. No text, no watermarks, no exaggerated acting.

### `S12` | `5:52–6:28`: Prohibiciones frente a demanda desde abajo
- **Ancla de narración:** `"Por eso las reglas simples no cierran la fricción."`
- **Cámara y lente:** Mapa ortográfico oscuro visto desde arriba recorriendo oeste a este Francia, China y Corea del Sur.
- **Luz y color:** Fondo `#0F172A`, costas `#F8FAFC`, arcos `#2563EB` y pines ámbar `#D97706`.
- **Metáfora visual:** Tres balizas encendiéndose en secuencia y fundiendo suavemente hacia ventanas de academias nocturnas.
- **Movimiento y animación:** Paneos suaves en arco con ondas ámbar en cada parada.
- **Rótulos en pantalla:** `FR 1956`, `CN 2021 DOBLE REDUCCIÓN`, `KR: 80.0% TUTORÍAS · 56.9% QUEJAS`.
- **Prompt de video listo para copiar:**
  > Minimalist dark-mode editorial cartography animation, 16:9 4K 24fps. Smooth sleek aerial camera glides across a matte deep-slate world map (#0F172A) with razor-thin chalk coastlines and subtle elevation grain. Three crisp circular beacons illuminate in sequence over Western Europe, East China, and South Korea with faint amber ripple rings pulsing outward against cool signal-blue travel arcs. Sophisticated documentary explainer tone, crisp precision, clean empty sky/ocean space for typography. No map text, no garbled country labels, no watermarks.

### `S13` | `6:28–7:18`: Escuelas y autoridades educativas nacionales
- **Ancla de narración:** `"Ahora subamos hasta las instituciones responsables de la educación nacional..."`
- **Cámara y lente:** Contrapicado simétrico de 24mm en fachada institucional sobria que disuelve a un medidor de cristal sobre pizarra oscura.
- **Luz y color:** Luz nublada fría pasando a `#0F172A`, `#2563EB` y aguja `#D97706`.
- **Metáfora visual:** Tres losas translúcidas apiladas presionando hacia abajo sobre una única aguja analógica de métrica sustituta.
- **Movimiento y animación:** Pulsos descendentes empujan la aguja hasta la zona límite ámbar mientras las barras laterales se encogen.
- **Rótulos en pantalla:** `AUTORIDADES EDUCATIVAS NACIONALES`, `LEY DE GOODHART`, `71% RECORTÓ ÁREAS`, `4–5% TRAMPAS`, `NCLB +0.22 DE`.
- **Prompt de video listo para copiar:**
  > Symmetrical architectural documentary shot blending into sleek motion graphics, 16:9 4K 24fps. Opening: monumental minimalist stone facade of a generic modern government education building shot from a calm low angle under cool overcast slate skies. Clean dissolve into a dark matte slate canvas (#0F172A) displaying three stacked translucent glass slabs pressing downward onto a minimalist precision analog dial gauge; the thin amber needle sweeps steadily toward the right limit zone as flanking indicator bars gently shrink. Authoritative editorial visual style. No flags, no readable signs, no text, no watermarks.

### `S14` | `7:18–8:00`: Cuatro bucles reforzadores y dos frenos débiles (`fig1`)
- **Ancla de narración:** `"Junte los cinco cuerpos y aparece la hipótesis central..."`
- **Cámara y lente:** Paneo ortográfico plano y retroceso firme a las `7:45` para abrir espacio al marco de la ecuación.
- **Luz y color:** Fondo `#0F172A` siguiendo el código de [`../figures/fig1-five-body-es.svg`](../figures/fig1-five-body-es.svg) (`R1–R4` ámbar, `D1–D2` punteados acero/azul).
- **Metáfora visual:** Cinco nodos en pentágono revelando sus arcos de retroalimentación secuencialmente y sello `MODELO SIN AJUSTAR`.
- **Movimiento y animación:** Los bucles `R1` a `R4` se dibujan uno a uno; los frenos punteados parpadean débilmente sin detener el ciclo.
- **Rótulos en pantalla:** `R1–R4 REFORZADORES`, `D1–D2 FRENOS DÉBILES`, `MODELO SIN AJUSTAR · r(J)`.
- **Prompt de video listo para copiar:**
  > Ultra-clean precision systems-diagram animation, 16:9 4K 24fps, deep matte slate background (#0F172A). Five minimal frosted circular nodes form an airy pentagon. Smooth luminous curved arrows in warm amber (#D97706) draw themselves sequentially in four interlocking loops, pulsing gently outward. Two thinner dashed outer lines in muted steel blue (#2563EB) flicker softly as fragile damping brakes that fail to stop the cycle. Slow confident pull-back revealing generous breathing margins for clean mathematical overlay text. Zero clutter, zero random letters, no watermarks.

### `S15` | `8:00–9:00`: 275 fuentes, 18,695 publicaciones y qué falta (`fig3`, `fig4`, `fig5`)
- **Ancla de narración:** `"Para mantener la evidencia limpia, el estudio separó tres capas..."`
- **Cámara y lente:** Deslizamiento horizontal limpio en 3 columnas desde una nube de puntos hacia tres paneles de barras verificadas.
- **Luz y color:** `#0F172A`, barras `#F8FAFC`, bigotes `#2563EB`, marcador aislado ámbar `#D97706`.
- **Metáfora visual:** Miles de puntos filtrándose hacia 2,328 y luego 723 barras ordenadas; todo se atenúa salvo un marcador pequeño de pares.
- **Movimiento y animación:** Filtrado suave en tres planos y transición en carrusel por las tres figuras verificadas.
- **Rótulos en pantalla:** `275 FUENTES · 320/320 CITAS`, `18,695 POSTS → 723`, `0–13 PARES`.
- **Prompt de video listo para copiar:**
  > Sleek scientific data-filtering visualization, 16:9 4K 24fps, matte deep-slate backdrop (#0F172A). Thousands of delicate pinpoints of chalk-white and signal-blue light drift downward cleanly through three translucent glass sorting planes, arranging themselves into crisp ordered horizontal bar clusters with fine error whiskers. At the midpoint, all bars dim quietly into muted steel while a single tiny amber bar (#D97706) glows distinctly at the bottom corner. Precise architectural pacing, high contrast, editorial clarity. No text, no gibberish digits, no watermarks.

### `S16` | `9:00–9:40`: El marcador de las 26 proposiciones
- **Ancla de narración:** `"¿Cómo salieron las 26 proposiciones del autor? Cero se sostuvieron completas."`
- **Cámara y lente:** Plano ortográfico fijo con cinco columnas translúcidas y sutil paralaje.
- **Luz y color:** `#0F172A`, `#2563EB` (`11 Parciales`), `#F8FAFC` (`6 Cuestionadas`), `#D97706` (`9 Sin probar`), marcos vacíos para `0`.
- **Metáfora visual:** 26 fichas de vidrio esmerilado girando en cinco columnas; al borde aparecen dos anillos punteados tenues (tutorías y EdTech).
- **Movimiento y animación:** Giro ordenado por filas durante 5 segundos con ritmo limpio.
- **Rótulos en pantalla:** `0 COMPLETAS · 11 PARCIALES · 6 CUESTIONADAS · 0 CONTRADICHAS · 9 SIN PROBAR`, `+ TUTORÍAS / EDTECH`.
- **Prompt de video listo para copiar:**
  > Crisp minimalist editorial motion graphic, 16:9 4K 24fps, centered orthographic view against a deep matte slate background (#0F172A). Twenty-six slim translucent frosted-glass tiles flip cleanly into five neatly spaced vertical columns: eleven glowing softly in signal blue (#2563EB), six in crisp chalk, nine in warm amber (#D97706), and two empty subtle outlines framing the zero columns. Toward the end, two faint dashed circular rings appear politely in the outer margins. Calm, impartial scientific scorecard aesthetic. No text, no letters, no watermarks.

### `S17` | `9:40–10:12`: Limitaciones y ética
- **Ancla de narración:** `"Conviene desconfiar justo donde el propio artículo pide desconfiar."`
- **Cámara y lente:** Travelling lateral lento frente a una mesa mate con carpetas de archivo ordenadas y un prisma de vidrio.
- **Luz y color:** Luz neutra suave de estudio con sombras discretas (`#0F172A`, `#64748B`, `#F8FAFC`).
- **Metáfora visual:** Estética archivística limpia evocando transparencia y límites honestos.
- **Movimiento y animación:** Desplazamiento calmo de 7 segundos con amplio espacio vacío a la izquierda para los rótulos.
- **Rótulos en pantalla:** `REVISIÓN RÁPIDA (NO PRISMA)`, `115 COMP. · 95 RES. · 65 META`, `IA CODIFICADORA · SIN DATOS HUMANOS`.
- **Prompt de video listo para copiar:**
  > Quiet refined documentary studio shot, 16:9 4K 24fps, 50mm lens, slow smooth lateral dolly across a dark slate architectural tabletop (#0F172A). A neat row of matte archival grey folders, a clear unetched glass prism, and a closed fountain pen rest in calm balanced symmetry beneath soft diffused overcast studio lighting. Clean uncluttered negative space on the left half for crisp editorial text, transparent honest tone, fine cinematic film grain. No text, no logos, no watermarks.

### `S18` | `10:12–11:30`: Agenda de la Sección 14 y cierre en bucle
- **Ancla de narración:** `"Eso nos devuelve a la Sección 14, el mejor punto para empezar a leer."`
- **Cámara y lente:** Transición arquitectónica desde cinco pilares luminosos de regreso al plano macro exacto de las cinco pilas de cuadernos de `S01`.
- **Luz y color:** `#0F172A` con bordes `#F8FAFC` y acentos ámbar `#D97706`, fundiendo hacia la lámpara cálida de `S01`.
- **Metáfora visual:** Cinco pilares del plan científico junto a las 9 fichas sin probar (`T3, T4, S4, S6, P1, P6, K1, M1, X1`), cerrando en calma sobre los cuadernos que la lámpara apaga suavemente.
- **Movimiento y animación:** Los pilares ascienden en equilibrio; en `10:48` funde suavemente hacia las cinco pilas inmóviles de `S01` mientras baja la luz.
- **Rótulos en pantalla:** `AGENDA SECCIÓN 14`, `SIN PROBAR: T3 T4 S4 S6 P1 P6 K1 M1 X1`, `NADIE ASUME ESE COSTO`, `v2.3.0-preprint · 22.12.2026 · DOI: PENDING`.
- **Prompt de video listo para copiar:**
  > Poetic science-documentary closing sequence, 16:9 4K 24fps. Opening: five crisp translucent architectural pillars rise in balanced alignment from a matte deep-slate floor (#0F172A), edged delicately in chalk white and soft amber light (#D97706), floating effortlessly with calm space between them. Seamless slow dissolve back to the exact 50mm macro composition of five neat stacks of school exercise books resting motionless on a dark oak desk under a warm tungsten desk lamp. The camera glides gently backward as the lamp slowly dims into calm slate shadow, leaving clean space for minimal closing credits. Zero text, zero logos, zero watermarks.
