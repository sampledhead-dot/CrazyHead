# CrazyHead · Hoja de proyecto

## Descripción
App web de Sampled Head (secuenciador/groovebox) en un solo `index.html`, con `sw.js` (caché `crazyhead-vX.YY`) y `manifest.webmanifest`.

## Arquitectura
- Todo en `index.html` (HTML, CSS y JS), publicado con GitHub Pages.
- `sw.js`: service worker con caché versionada. Al cambiar la versión se cambia también el nombre de la caché.
- También se distribuye dentro de las apps de Windows, Mac y Android de SH-apps, que se actualizan solas desde este repositorio.

## Reglas permanentes
- **Móvil y zoom (regla de todas las apps de Sampled Head, desde 26.12.7)**: toda zona que se pueda ampliar (rejillas, piano roll, formas de onda, secuenciadores…) se amplía pellizcando con dos dedos y se desplaza con dos dedos; un dedo sigue editando. En el móvil (desde 360 px de ancho): una vista cada vez con pestañas grandes abajo, botones de ~44 px, textos de 12 px o más, etiquetas estrechas, lo poco usado tras «⋯ Más» y nada cortado. Probar con tamaños de móvil y gestos de dos dedos. Detalle en la hoja de SH-apps («Móvil y zoom — REGLA»).
- Cada actualización sube la versión (visible en la app y en el nombre de la caché).
- Entrega numerada en zip (`crazyhead-vX.zip` con carpeta `crazyhead-vX`), versión standalone de un solo archivo, informe de error `.txt` y esta hoja.
- **Zona segura:** nada interactivo en la franja de la hora, la batería o la cámara: la cabecera usa `env(safe-area-inset-top)`.

## PumpHead (1.29)
Pestaña **Pump**: motor y panel de PumpHead (`PumpHead/web/pumphead.js` y `ph-ui.js`) entre `<!--PH:BEGIN-->` y `<!--PH:END-->`;
código en `/* 1.29: pestaña PumpHead */`. **Tiempo**: `phClock()` → el paso `Sch.gs` suena en `Sch.grid` (negras = `Sch.gs/4`), al
AudioWorklet cada 50 ms; solo con ▶. **En vivo**: Máster (entre `eng.mg` y la salida, lo último) o un loop (entre `sum` y `sck`, lo
primero del canal; desde la 1.31 — antes entre `sck` y `pan`, que falla con el compresor del loop encendido). **Exportar**: `renderMix` envuelta sobre la de BoomHead; en un loop: loop solo → PumpHead → BoomHead/GlitchHead
si están en ese loop → suma al resto → GlitchHead y BoomHead del máster. Ajustes en `localStorage['crazyhead.ph']`.

## BoomHead (1.28)
Pestaña **Boom**: motor y panel de BoomHead (`BoomHead/web/boomhead.js` y `bh-ui.js`, los mismos que en Tono-Pad, SampledHead
App y la web) copiados en `index.html` entre `<!--BH:BEGIN-->` y `<!--BH:END-->`; código de la pestaña en `/* 1.28: pestaña BoomHead */`.
- **En vivo** (`BHX.t`): Apagado, Máster (entre el compresor y la ganancia final, después de GlitchHead) o un loop A–D (entre su
  panorama y su `vol`, antes de GlitchHead). Ajustes y preset en `localStorage['crazyhead.bh']`.
- **Exportar**: `renderMix` envuelta otra vez (sobre la de GlitchHead): en el máster procesa la mezcla; en un loop, ese loop solo
  → BoomHead → GlitchHead si está en el mismo loop → suma al resto (→ GlitchHead si está en el máster). Si GlitchHead está en
  otro loop distinto, ese loop sale sin GlitchHead en la exportación (caso raro).
- **Procesar un loop**: como Glitch (offline en Worker, Deshacer, ⬇ WAV).

## GlitchHead (1.21)
Pestaña **Glitch**: el motor y el panel de GlitchHead (Shred · Haze · Split; repo `GlitchHead`) van copiados dentro de
`index.html` entre `<!--GH:BEGIN-->` y `<!--GH:END-->` con `node ../GlitchHead/tools/embed.js index.html` (no editar ahí).
El código propio de la pestaña está en el bloque `/* 1.21: pestaña GlitchHead */` al final.
- **En vivo** (`GHX.t`): Apagado, Máster (entre `eng.out` y el compresor) o un loop A–D (entre su `vol` y `eng.out`).
  Un solo AudioWorklet. Ajustes en `localStorage['crazyhead.gh']` (no van en los proyectos ni en las escenas).
- **Exportar**: `renderMix` está envuelta: con GlitchHead en el máster procesa la mezcla ya renderizada (va después del
  compresor, en vivo va antes); en un loop renderiza ese loop solo, lo procesa y lo suma al resto.
- **Procesar un loop**: procesa el audio de un loop (offline, en Worker) y lo carga en otro o en el mismo, manteniendo los
  cortes si se marca; «Deshacer» recupera lo que había (o vacía la ranura si estaba vacía). ⬇ WAV del loop procesado.

## Historial
- **27.01.8** (02-01-2027): el informe cuenta los golpes nativos y los que van por la web con su motivo (efecto, puerta, tape stop, sidechain, compresor, grabando la salida…). Con el programa 27.01.8, el sonido nativo puede ir por AAudio exclusivo (MMAP).
- **27.01.6** (02-01-2027): **sonido nativo en la app de Android** (`SHNat`): los golpes de una pista sin efectos (filtro, bit, saturación, delay, dub, reverb, puerta, tape stop, sidechain, compresor ni FX aleatorios) y sin grabar la salida suenan por la salida nativa del programa 27.01.6, con tono, tramo, panorama, ataque de 2 ms y corte monofónico. El compresor del máster no se aplica en ese camino. Ajuste junto al botón de latencia.
- **26.12.98 (24-12-2026)**: al exportar el set de Move sale el botón «Probar en el Move» (`SH.move.offer`): lo toca el motor real si MoveLab está abierto en el ordenador.
- **26.12.97 (24-12-2026): set de Ableton Move con la pieza común `SH.move`** (`sh-core.js`; petición del usuario: «añade todo lo aprendido de Move a las otras apps»).
  - Fuera la plantilla `MOVE_TPL` y `mvFix`/`mvJson`: el set lo monta `SH.move.build` y lo repasa `SH.move.check` (notas pisadas, fuerza 1–127, colores 0–25, un solo clip sonando por pista). 
  - Los cortes suenan al volumen de la app (antes, 12 dB por debajo), el set lleva el tono y la escala del primer loop (antes salía en Hirajoshi) y cada pista su nombre.
  - Arreglado: un loop en modo «seguir el tempo» no llevaba su cambio de tono al Move.
  - Comprobado con el sistema oficial 2.1.6 del Move en marcha (validador de Move Manager y el audio que saca su motor); no en la máquina física. Comparado con el render de la app: menos de 1 dB de diferencia, descontando el máster (que no va en el set).
- **26.12.86** (23-12-2026) — **Proyecto de Ableton Live compatible con Live 12.3**: la plantilla venía de Live 12.4 y Live 12.3.2 no la abría («Necesitas Ableton Live 12.4.16…»). Piezas pasadas a 12.3.2 (`tools/als_live123.py`). Además se abre en la vista Session, donde están los clips, y cada pista lleva el nombre de su loop. Probado en el Live 12.3.2 del usuario: Simpler y Drum Rack.
- **26.12.58 (16-12-2026): exportar a Koala corregido** (comprobado con un proyecto real de Koala 2.0.33 del usuario): Koala cuenta **4096 pulsos por negra** (16 384 por compás de 4/4), no 15 360 por compás; antes las notas quedaban un 6 % antes de su sitio y el último compás se quedaba corto. También: tono de cada nota (`pitch`) y afinación del pad (tune + fine, ±24) y las claves nuevas del pad (`bitDepth`, `color`, `quantumLoop`). Probado en navegador headless (23 notas de 23, ticks 1024/1365/1707…); no probado abriéndolo en Koala real.
- **26.12.31 (05-12-2026): Stems (Editor, CrazyHead, SP Bank Head)**: el modelo Demucs 6s (fp16weights) con onnxruntime-web 1.20.1 falla siempre al crearse en WASM con optimización 'all'/'basic'/'extended' (lanza un número, p. ej. 2425937888, y luego «Aborted()»); solo funciona con `graphOptimizationLevel:'disabled'`. Ahora se usa siempre 'disabled' en WASM. El Editor además reinicia el motor solo (recarga ort con otra URL) tras un fallo, sin recargar la página.
- **26.12.17** (04-12-2026): **envíos directos** (petición del usuario): botón ⇢ arriba, junto a ⋮: «Cortes + secuencia → SP Live Head» (cada loop a un banco de pads, corte n → pad n, variantes con tono o al revés a otro banco; la secuencia de todos los loops a un patrón nuevo con el tempo; paquete de sh-core 1.8.1), «Loops y mezcla» y «Cortes como kit» a SampledHead App, «Mezcla → Editor» y «Otra app…».
- **26.12.0** (01-12-2026): **versión común de Sampled Head.** Todas las apps (web, escritorio, plataforma, Android y portal) llevan el mismo número AA.MM.N y avanza en todas con cada entrega (`SH-apps/scripts/version.py --next`). Los plugins VST y MPC siguen con su número.
- **1.32** (14-12-2026): PumpHead 1.1 (el bombeo baja en curva, sin clic).
- **1.31** (14-12-2026): **PumpHead no se podía activar en un loop con su compresor encendido** (informe del usuario: «disconnect: the given destination is not connected» en `phRoute`). Con FX › comp > 0 el canal va `sck → cp → pan`, no `sck → pan`. Ahora PumpHead entra entre `sum` y `sck` (lo primero del canal), y las desconexiones van protegidas.
- **1.30** (14-12-2026): BoomHead 1.1 (Boom por nota: teclado de una octava + octava 1 o 2, o por Hz).
- **1.29** (13-12-2026): pestaña **Pump** con **PumpHead** (bombo, secuenciador al tempo de CrazyHead y sidechain), en vivo o procesando un loop.
- **1.28** (13-12-2026): pestaña **Boom** con **BoomHead** (bus de batería al estilo del Drum Buss de Live), en vivo en el máster o en un loop, o procesando un loop.
- **1.27** (01-12-2026): «Guardar proyecto» (y los demás «Guardar…»/«Exportar…» que piden un nombre) no hacían nada en las apps de escritorio: Electron no admite `window.prompt()`. Ahora el nombre se pide con un cuadro propio (`shAsk`, promesa) en web, escritorio y Android.
- **1.26** (01-12-2026): «🔗 Cargar enlace» bajo «📂 Cargar» (caja `SH.media.box`, sh-core 1.7.0): YouTube, SoundCloud, Bandcamp… en el programa de escritorio (yt-dlp) y en Android (NewPipeExtractor); el audio entra por `#file` como un archivo elegido a mano. Probado en Chrome con el puente de escritorio y el de Android simulados; sin probar en el programa ni en el móvil reales.
- **1.25** (28-11-2026): icono nuevo con el estilo del logo de Sampled Head (círculo naranja con sombra, aparato en crema con huecos naranjas y pegatina negra inclinada con el nombre), como FuzzHead, GlitchHead y TapeHead. Archivos `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `apple-touch-icon.png` y `favicon-32.png` (los iconos ya no van incrustados en base64 en el HTML ni en el manifiesto). Fuente: `gen.py` del chat (SVG → PNG con Chrome).
- **1.24** (24-11-2026): el «⋮» (Mezcla y exportar) pasa a ser el **menú común «☰ Menú»** de todas las apps (sh-core 1.5.0, `SH.ui.menu`): mismas secciones desplegables y en el mismo orden — Proyecto · Importar · Exportar · Otras apps · Copia de tus datos · Ajustes · Ayuda (guía e informe .txt) —; recuerda la sección abierta; los botones de siempre siguen haciendo lo mismo (el menú los pulsa); «⇄ Apps» va dentro (Otras apps, con el número de recibidos en el botón ☰). Master y Swing en Ajustes → Mezcla (`#mixkg`).
- **1.23** (24-11-2026): **arreglo**: la base `crazyhead` se abre sin número de versión fijo y crea los almacenes que falten (`openStores`); una copia .shdatos sumada en la app única de Android podía dejarla en otra versión y la app no podía abrirla. sh-core 1.4.1.
- **1.22** (24-11-2026): **más rápido con muchos cortes** (la onda, los tramos y los marcadores se dibujan una vez y se reutilizan —en el móvil emulado el fotograma pasó de ~33 a ~18 ms con 64 cortes en 4 loops—; la detección de golpes calcula el análisis una sola vez en vez de hasta 14; con más de 24 cortes solo se numera 1 de cada 4). **Región antes de trocear y Consolidar**: al cargar un audio (o con «✂ Región») se abre el editor del grabador con ese audio; «Consolidar y trocear» deja solo la parte elegida y vuelve a detectar golpes (opción «Preguntar al cargar»). **WAV exportados exactos**: mezcla y stems por pistas duran justo los compases elegidos; la cola se suma al principio (`loopCut`). **Enviar a SampledHead en las apps instaladas** (Android, Windows/Mac): por la bandeja común de sh-core en vez de `fromCrazyHead` (que no cruza entre apps instaladas); lo recibido del sampler conserva los cortes (`meta.cuts`).
- **1.21** (20-11-2026): pestaña **Glitch** con GlitchHead 1.0.0 (en vivo en máster o en un loop, procesar un loop y
  cargarlo en otro, incluido en WAV mezcla/por loop y ⏺ REC). Pestañas más compactas en móvil.
- **1.20** (19-11-2026): golpes fijos con **probabilidad** (100/75/50/25 %, estable por paso hasta regenerar: `D.pinProb`) y **por compás** (chips «Todos / 1…n»: `D.pinBars`, máscara de bits como el sidechain). `pinCell` decide; al cambiarlos se reaplican las columnas fijadas (`pinApply`). Recibe del sampler 1.68 los cortes del Chop al «Enviar pad a CrazyHead» (campo `cuts`, ya soportado).
- **1.19** (19-11-2026): conexión con todas las apps de Sampled Head (sh-core): botón «⇄ Apps» con «Recibido» y «Enviar a…»; en Windows/Mac usa la carpeta Documentos/SampledHead. Lo recibido entra en los loops A–D. En escritorio el modelo de stems va a la carpeta compartida. El sw ya no borra cachés de otras apps.
- **v1.18** (19-11-2026) — zona segura: la cabecera (y, donde las hay, las ventanas a pantalla completa y la barra inferior) deja libre la franja de la hora, la batería y la cámara del móvil con `env(safe-area-inset-*)`. Comprobado en Chrome simulando un móvil con 48 px arriba y 24 px abajo: ningún botón tapado. En ordenador no cambia nada.

## Límites conocidos
- GlitchHead (1.21): probado en Chrome headless (en vivo, procesar, deshacer, render con y sin GlitchHead); no oído en un
  móvil real. Sus ajustes no se guardan en los proyectos `.crazyhead`. En el máster, el WAV exportado aplica GlitchHead
  después del compresor (en vivo va antes): puede sonar algo distinto con niveles altos.
- Golpes fijos por probabilidad/compás (1.20): probada la lógica en Chrome headless; no oído en un móvil real.
- Esta hoja se creó en la v1.18; el historial anterior no está documentado aquí.
- Zona segura comprobada en un móvil simulado (Chrome); no en un móvil real.
