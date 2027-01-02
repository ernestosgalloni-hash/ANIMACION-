# Estado del proyecto de animación (actualizado 2026-12-04)

Este archivo es la memoria del proyecto: se actualiza cada vez que se decide algo importante.

## Reglas del canal (decididas por Ernesto)
- Shorts animados de historia cristiana, figuras blancas sin cara, Remotion 1080×1920 a 30 fps. Voz Kokoro solo para borradores; ElevenLabs solo en el video final aprobado. Las voces finales las graba él si hace falta.
- Cuando se menciona un versículo: se cita (texto en pantalla y en la voz) y se dice dónde está (libro, capítulo, versículo), integrado en la frase. El texto en pantalla es literal de la Biblia.
- Guiones: explicación directa, no suspenso ni dramatización; el gancho se responde de entrada. Debe sonar a una persona con buena oratoria, no a IA.
- Gramática argentina: futuro con "van a" (se van a juntar). Sin "che"/"boludo" forzados. Sin muletillas tipo "imaginate eso". El tiempo va adelante ("Años después, Pablo dice lo mismo"); no usar "después" suelto al inicio, usar "luego", "también", "esto se confirma en".
- Pocas citas y pocas menciones del nombre del profeta. Numerar los beats para que sea fácil señalar qué frase corregir.
- Personajes históricos representativos (ropa, pelo, rasgos); sin objetos en la mano al presentarlos. A Dios nunca se lo muestra como figura humana.
- Estética: sepia oscuro y pergamino; cielo estrellado para temas modernos; beige para ubicar la historia. No usar fondo azul ni pizarrón de tiza. Transiciones cortas.
- Temas doctrinales: presentar las posturas con justicia.
- Efectos de sonido: los sintetizados no le gustaron; reemplazar por grabaciones reales (Biblioteca de audio de YouTube y CC0). Música: Biblioteca de audio de YouTube; él baja los temas.
- Guardar recursos nuevos en el kit solo cuando un video queda aprobado como final.
- Red de videos (19 temas encadenados): Ernesto la saco del registro el 1/1/2027; no proponerla como plan vigente. El registro es el artifact "Kit de shorts — registro" (`62ec4a44-ef9a-42be-92cb-aa6fc6051c27`, coleccion `temas`); la hoja "Red de videos" quedo vieja. Cada video responde una duda y abre otra.

## [CERRADO, era solo una prueba] Video 01 – Zacarías (¿Dios tiene un plan para salvar a los judíos?)
- v2 entregado (`zacarias_plan_israel_v2.mp4`), pero el guion se reescribió. Falta: aprobación del guion v3 (10 beats, gancho A; citas Zac 12:3 y 12:8, 14:4, 12:10, Is 53:5, Zac 13:1, Rom 11:26), voz nueva, escenas y tarjetas de versículo para los beats nuevos, render y loudnorm.
- El final que enlazaba con el video 2 hay que reemplazarlo por una pregunta abierta nueva; ajustar la hoja "Red de videos" porque la lanza e Isaías ya se cubren en el video 1.

## Kit y pendientes de imágenes (Gemini)
- Hoja "Faltantes del kit de shorts": prompts pendientes en las filas 102–201 (FON-089..176, ACC-03, OBJ-08..15, SER-02, TOC-03, TOC-04). FON-088 Milán y FON-115 Plaza de San Pedro ya procesados.
- 18 fondos por reenviar en tamaño completo (≈1438×2576; las vistas de 286×512 no sirven): Jerónimo, ermitaño, Uz, cenizas, Canossa, Asís, Constanza, Zúrich, Ávila, Tudor, Putifar, Aldersgate, barco, India; más 3 sin identificar (calle con balcones, patio de castillo, calle con farol).
- Tocados y accesorios todavía no encajados en la figura (18 tocados, 19 accesorios); sombrero de Zuinglio vino con pelo; tumba cerrada de Lázaro opcional.
- Plan: con Multiagent Core (browser_task gemini) pedir las imágenes a Gemini directamente y cargarlas al catálogo.

## Herramientas y rutas
- Render: `npx remotion render src/qf/zac2.jsx Zac2 out.mp4 --browser-executable=/usr/bin/google-chrome --crf=20 --concurrency=2`, luego `ffmpeg loudnorm I=-14:TP=-1.5:LRA=11`.
- Kit publicado: https://claude.ai/artifact/6QHnKUQGhyQ6g8fabpcgia · Fondos: https://claude.ai/artifact/BFZ5ASfeszN4SchbtxGsvX · Skill: `shorts-figuras-blancas`.
- Hoja de faltantes: https://claude.ai/artifact/DNaMi11mVo1HaygnGwEYZR

## Imágenes por Gemini con Multiagent Core (4 dic 2026)
- Multiagent Core se arregló para imágenes: `browser_task` con `service=gemini`, `images=true` y `folder="animacion"` guarda las imágenes en tamaño completo en el Drive de Ernesto (Mi unidad/Multiagent Core/animacion); se leen con el conector de Google Drive. Lotes: `prompts=[...]` y `browser_results`. Primero probar con 1 imagen (fondo de Jerónimo, FON-089), después un lote de 3–4, después el resto.
- Bloqueo en el chat donde se hizo el arreglo: Claude conservaba el esquema viejo de `browser_task` y mandaba `images` como texto (error "expected boolean, received string"). Se resuelve abriendo un chat nuevo, o reconectando el conector, para que cargue el esquema nuevo.

## Avance de imágenes (7 dic 2026)
- Multiagent Core con Gemini funciona: `browser_task` (`service=gemini`, `images=true`, `folder="animacion"`) y lotes con `prompts=[...]` + `browser_results`. Cada pedido devuelve 2–3 variantes de ~3 MB en Drive: `Multiagent Core/animacion`. Truco: empezar cada prompt con su código ("FON-090: ...") para que el archivo quede nombrado con él.
- Hechos: FON-089 (Jerónimo, 2 versiones, sin código en el nombre), FON-090 (ermitaño), FON-091 (Uz), FON-093 (Canossa). Falta elegir la mejor variante de cada uno y pasarla al catálogo.
- FON-092 ("cenizas") se salteó: el prompt de la hoja quedó cortado y no se sabe qué escena era. Los prompts de la hoja con comas dentro del paréntesis (p. ej. FON-091) vienen truncados: revisar antes de mandar. FON-093 decía "emperador descalzo" pero el prompt pide sin personas; se sacó.

## Generación masiva de imágenes (7–8 dic 2026)
- Se mandan 93 pedidos (uno por chat de Gemini, máx. 3 imágenes por chat para que no "delire"). Estado y archivos de Drive: `catalogo/imagenes_gemini_estado.json`.
- Hechos: FON-089..098 (salvo 092, que era resto cortado de Uz) y una variante de FON-105, 106, 112. Fallaron con HTTP 503 del servidor (rachas de pedidos juntos): 099–104, 107–111, 113, 114. Sin enviar: el resto.
- Con la PC apagada el respaldo en la nube no genera imágenes (Gemini sin sesión): los jobs quedan en cola esperando la PC. Hace falta la PC prendida para generar.
- Pendiente tras generar: elegir variante, pasar a 1080×1920 y cargar al kit/catálogo (hojas 3×3: separar con split_sheets.py + clean_white.py).

## 8 dic 2026 (noche)
- Hechos además: FON-099, 100, 101, 103, 104, 107, 108 (ids en `catalogo/hechos.txt`). Cola completa de lo que falta: `catalogo/cola_gemini.json` (82 pedidos; ya hechos los anteriores).
- Diagnóstico del chat de Multiagent Core: los 503 eran de Cloudflare al subir ~10 MB juntos (la imagen se generaba y se perdía). Arreglo en PR multiagent-core#85 + agente v15. Ernesto tiene que hacer merge del PR y actualizar el agente. La nube nunca genera imágenes de Gemini (Google rechaza la sesión copiada): hace falta la PC prendida.
- FON-111 (Berlín años 30 con desfile): Gemini lo rechaza por seguridad; reformular como "calle de Berlín de los años 30, edificios y tranvía".
- Fallidos por 503 a reintentar: FON-102, 109, 110, 113.

## 9 dic 2026 — Generación completa
- Generadas todas las imágenes pendientes de la hoja (FON-089..176, OBJ-08..15, ACC-03, SER-02, TOC-03, TOC-04), 2 variantes por pedido, en Drive `Multiagent Core/animacion` (el nombre de archivo empieza con fecha y lleva el código, p. ej. `...-fon-124-...-1.jpg`). Job ids por código en `catalogo/jobs_log.txt` y `catalogo/imagenes_gemini_jobs.json` (browser_result devuelve los links).
- Excepciones: FON-092 (prompt cortado, se omitió), FON-115 ya estaba. FON-105, 106, 112 tienen 1 sola variante. Basura a borrar en Drive: `20261208191730/31/41-fon-099/100/101-...-1.jpg` (capturas de la nube).
- Prompts reescritos sin personas: FON-111 (Berlín sin desfile), 114 (basílica sin obispos), 123, 124, 135, 175, etc.
- Falta: elegir variante, bajar, pasar a 1080×1920 (fondos) o separar hojas (split_sheets.py + clean_white.py) y cargar al kit (artifact) y catalogo.json. Bajar desde Drive por el conector cuesta ~1,6k tokens por imagen.

## 9 dic 2026 — Carga al kit (parcial)
- Cargados al kit de fondos (artifact BFZ5…, versión 1796780171) 39 fondos de Gemini: FON-089, 090, 094–104, 107–111, 113, 114, 116–128, 130–134, 141 (nombres en `catalogo/` y en catalogo.json del kit principal, clave `id` = código FON).
- Faltan por bajar de Drive: FON-135..140, 142..176, OBJ-08..15, ACC-03, SER-02, TOC-03/04. Bloqueo: el conector de Drive solo guarda a disco algunas descargas (las que se muestran sin ruta no quedan), y el shell no puede acceder a drive.google.com. Hace falta otra vía (p. ej. que Multiagent Core suba las imágenes a este repo).
- Regenerados en Gemini (job ids en `catalogo/jobs_log.txt`): FON-091, 093 (habían salido iguales al ermitaño por el bug del lote en el mismo chat), 105, 106, 112 (eran capturas de pantalla).

## 15 dic 2026
- Límite diario de imágenes de Gemini alcanzado: las 5 regeneraciones (FON-091, 093, 105, 106, 112) fallaron ("Límite de imágenes/generación"). Reintentar otro día.
- Descarga sin gasto de tokens: ni drive.google.com ni el host del worker de Multiagent Core están en el allowlist del sandbox; solo github.com. Pedido enviado al chat de Multiagent Core (865a7e76): agregar commit de las imágenes generadas al repo ANIMACION- (carpeta catalogo/gemini_raw/) para hacer git pull y procesar sin bajar por el conector. Queda en cola (PC apagada).

## 29 dic 2026 — Fondos cargados al kit (COMPLETO salvo 5)
- Cargados los 41 fondos FON-135..176 (salvo 141 ya estaba): imágenes 1080×1920 + índice visual + catalogo.json. Fondos artifact ahora 208 archivos, catálogo 513 entradas. Total fondos en el kit: 207.
- Bajada desde Drive con el conector de Google Drive (el método "sin tokens" por repo nunca funcionó: el chat de Multiagent Core falló al codearlo, y el host del worker sigue bloqueado en el sandbox).
- PENDIENTE 1 — regenerar 5 fondos: FON-091 (Uz), 093 (Canossa), 105 (Metropolitan Tabernacle), 106 (East End), 112 (celda prisión). Siguen fallando por "Límite de generación/imágenes" de la cuenta de Gemini de Ernesto (no es la PC). Reintentar cuando el límite se reponga. Prompts reworkeados listos (ver jobs anteriores FON-xxxb).
- PENDIENTE 2 — 12 hojas de objetos/tocados (OBJ-08..15, ACC-03, SER-02, TOC-03, TOC-04): generadas y en Drive (Multiagent Core/animacion), pero NO cargadas. Necesitan: bajar, separar la grilla 3×3 (split_sheets.py), limpiar el blanco (clean_white.py), y los tocados/accesorios encajarlos a la figura (fit_assets.py/fit_acc.py) — paso que Ernesto revisa. IDs de Drive en catalogo/variante1_ids.txt (rama contenido-inicial).

## 29 dic 2026 (tarde) — Objetos cargados
- Cargados al kit los 64 objetos de OBJ-08..15 (aprobados por Ernesto): PNG + catalogo.json (576 entradas, clave `id` = hoja) + index.html. `cepo_madera` pasó a `yugo_madera` (la imagen es un yugo). `caballo_ensillado` reemplaza al anterior, que tenía la cabeza cortada.
- Corregidos dos fondos cruzados: `bosque_efrain` y `anfiteatro_lyon`.
- REGLA: al bajar varias imágenes de Drive a la vez, NO asignar códigos por orden de llegada o fecha (así se cruzaron 7 de 8 hojas y 2 fondos). Asignar mirando el contenido, y revisar la hoja de control imagen + nombre ANTES de mandarla o publicar.
- Recortes: los objetos con cuerdas o hilos (arpa) pierden detalle si se rellenan los huecos por zona; usar transparencia por diferencia con el fondo. Los fuegos y brillos, igual.
- PENDIENTE: ACC-03, SER-02, TOC-03, TOC-04 (los tocados y accesorios llevan encaje en la figura) y los 5 fondos frenados por el límite de Gemini.

### 29 dic 2026 (noche) — Tocados y accesorios encajados, esperando OK de Ernesto
- Cargados `anillo_sello_real` y `carnero_embistiendo` (SER-02 pedía la bestia de la tierra y salió un carnero común).
- 11 tocados y 5 accesorios ya encajados: fuentes, medidas (`toc.json`, `acc.json`), `lib.jsx` con la capa nueva `top` (accesorio por encima de los brazos, para las charreteras) y la prueba en `catalogo/encajes_dic29/`. Falta: OK de Ernesto y sumarlos al kit (fuente + json + vista + catalogo + index + lib).
- `estola_bordada_gorjal` se había pedido como la placa "Santidad a Jehová" del sumo sacerdote: no sirve para eso.
- Gemini volvió a generar (límite repuesto), pero el agente de la PC falla al bajar: "sin botón de descarga; Failed to fetch". Pedidos: SER-03 (mujer vestida de sol con 12 estrellas), FON-091, 093, 105, 106. Falta pedir FON-112. Hay que arreglar la descarga en Multiagent Core o bajar las imágenes a mano de los chats de Gemini.

### 29 dic 2026 (cierre) — 16 encajes cargados
- Ernesto aprobó los encajes: 11 tocados y 5 accesorios sumados al kit (fuente, medidas, vista, catalogo.json con 594 entradas, index.html y `lib.jsx` con la capa `top`). Las 12 hojas quedaron terminadas.
- Los 5 pedidos a Gemini de hoy fallaron al bajar la imagen; Ernesto le pasa el diagnóstico al chat de Multiagent Core. Jobs: SER-03 b09fc4d3-b45d-4a5c-aec6-f02720f86aae, FON-091 aae49170-d621-460b-87b4-914fe3e47214, FON-093 88a7a914-6b83-4b57-acb0-7762200f7ab7, FON-105 62cebdc7-df9c-4fda-aafa-204c8600f362, FON-106 26014533-3898-45ca-93b4-ca4ed081fcfa. FON-112 sin pedir.

### 29 dic 2026 (22 h) — Lote de Gemini terminado
- Multiagent Core v16 arregló la descarga (probado: 6 de 6 bajaron en tamaño completo).
- Cargados: `mujer_vestida_sol` (SER-03, 12 estrellas) y los fondos `hacienda_job_uz` (FON-091), `castillo_canossa` (093), `metropolitan_tabernacle` (105, se le borró un micrófono moderno), `east_end_londres` (106), `celda_prision_s20` (112). Kit: 212 fondos, 267 objetos, 68 tocados, 42 accesorios; catalogo.json con 600 entradas.
- No queda ninguna hoja ni fondo de la cola pendiente de cargar. OJO: 18 tocados y 19 accesorios de tandas anteriores están en el kit pero SIN encajar en la figura (`ajustado: false`).
- OPCIONAL: pedir la bestia de la tierra (Ap 13) y la placa "Santidad a Jehová", que no salieron como se pidieron.
- SIGUE: efectos de sonido y músicas reales (los sintetizados no le gustaron).

- 29 dic: el guion v3 se recuperó del chat y quedó en `videos/video-01-zacarias/guion_v3.md`. Queda solo como archivo (ver abajo).

### 29 dic 2026 (22:36) — Zacarías cerrado
- Ernesto aclaró que el video de Zacarías era solo una prueba: no hay guion que aprobar ni video que terminar. No volver a proponerlo como pendiente.

### 29 dic 2026 (22:45) — Skill actualizada
- Se propuso a Ernesto la actualización de `shorts-figuras-blancas` (18 cambios: fondos en su propio artifact, reglas de guion, procedimiento de Gemini, listas al día, límite de 512 archivos). `skill/SKILL.md` de este repo sigue siendo la versión anterior: copiar la nueva cuando Ernesto la guarde.
- `skill/codigo/lib.jsx` ya es la versión actual (capa `top`).

### 29 dic 2026 (23 h) — Los 37 sin encajar: encajados, esperando OK de Ernesto
- En `catalogo/encajes_dic29_b/`: 18 tocados y 22 accesorios (fuentes, medidas `toc37.json`/`acc37.json`, `prep37.py`, prueba). `joyas_reina` se dividió en collar_reina, aros_reina y brazaletes_reina; `arco_carcaj` en arco y carcaj. `gorro_zuinglio` (TOC-05) y `casco_centurion` (TOC-06, de frente) son imágenes nuevas de Gemini.
- `lib.jsx` tiene una capa nueva `back` (detrás del cuerpo, para el carcaj). Todavía no está en el kit.
- `casco_filisteo_penacho` (TOC-07) también es imagen nueva de Gemini: corona de plumas sobre banda de bronce. Total: 18 tocados y 22 accesorios.
- AL CARGAR, por el límite de 512 archivos: juntar las imágenes de `vista/` en una sola lámina (sprite) en vez de mover los 279 objetos a otro kit. Libera 74 archivos.
- 23:14: Ernesto marcó 6 mal: tiara_babilonica, birrete_doctor, espada_cinto, grilletes, brazaletes_reina, bolsa_monedas. Rehechas: tiara sin la boca de abajo y menos alta; las otras 5 con imágenes nuevas de Gemini (TOC-08, ACC-04 a ACC-07). Falta su OK para cargar las 40.
- REGLA: lo que va puesto se pide a Gemini exactamente de frente, sin que se vea el agujero ni el interior. Cinturones del ancho del cuerpo, con lo que cuelga incluido en la misma imagen. Brazaletes y grilletes van uno por muñeca, inclinados 8° como el brazo.

### 29 dic 2026 (23:45) — Kit de imágenes completo
- Cargados los 40 encajes (18 tocados y 22 accesorios) y 12 imágenes nuevas: fondos constantinopla_bizantina, jerusalen_olivos_siglo1, bodas_cana, incendio_roma_neron, reconstruccion_templo_zorobabel y arca_monte_ararat (FON-177 a 182); seres bestia_tierra, macho_cabrio_daniel8 y caballo_blanco/rojo/negro/palido (SER-04 a 06). `turbante_sumo_sacerdote` rehecho con la placa קדש ליהוה (TOC-09; el texto se graba por código, Gemini no escribe bien hebreo).
- Totales: 218 fondos, 272 objetos, 68 tocados y 45 accesorios, todos encajados (ya no existe `ajustado: false`). catalogo.json: 615 entradas.
- `vista/*.jpg` ya no existe: las muestras están juntas en `vistas.jpg` (12 columnas de 270x360, tocados y después accesorios, en orden alfabético). El kit principal quedó en 434 de 512 archivos.
- La capa nueva `back` de `photoAcc` (detrás del cuerpo) es para el carcaj.
- SIGUE: solo sonidos y músicas reales. Ernesto guardó la skill del 29 a las 22:43 (copiada en `skill/SKILL.md`); después se le propuso un ajuste con los totales finales: copiarlo cuando lo guarde.

### 30 dic 2026 — Efectos de sonido reales (falta el OK de Ernesto)
- Fuente: paquete Sonniss GDC 2026 (5 zips, 347 wav). Licencia leída en el PDF del paquete: uso comercial, de por vida, proyectos ilimitados, sin crédito. PROHIBIDO vender los efectos sueltos tal como vienen y usarlos para entrenar IA. Si el kit se vende o se comparte, van sin esta carpeta: que cada uno baje el paquete.
- 78 efectos recortados y nivelados. NO van en este repo (es PÚBLICO): están en el Drive de Ernesto, `Multiagent Core/animacion/efectos_kit.zip` (ahí, granizo +15 dB, fogata +20, tic_tac y cerradura +8 con limitador), y van al kit privado cuando dé el OK. Acá queda solo la lista en `audio/efectos_reales/` (`fuentes.json` = archivo original de cada uno). Del 01 al 87 mantienen el número de los sintetizados que reemplazan; del 100 en adelante son nuevos.
- vidIQ: la biblioteca de efectos tiene licencia dudosa (secciones 2 y 4 de sus términos se contradicen); mail enviado a support@vidiq.com el 30/12. Lo GENERADO con vidIQ sí se puede usar aunque se cancele (sección 14).
- Biblioteca de audio de YouTube: descartada, porque también publica en Instagram y TikTok.
- Cómo se bajó: Google frena los zips originales; se copiaron al Drive de Ernesto y se leyeron desde el servidor de Composio. Las copias quedaron en su papelera.
- SIGUE: OK de Ernesto sobre la muestra, cargar al kit, buscar los efectos que el paquete no trae y las músicas.

### 30 dic 2026 (21:15) — Los 347 efectos en un artifact propio
- Ernesto pidió procesar TODOS los del paquete. Están en el artifact privado "Kit de shorts — efectos" (slug cc0d20c0-90db-4165-b189-eb9fff8a2dc4), donde él los escucha y marca los que descarta (botón "Copiar descartados").
- `efectos.json` = lista (id, num, nombre, cat, dur, tipo, fuente, pack). El sonido está en `packs/<categoria>_<n>.json` como {id: mp3 en base64}: bajar solo los packs necesarios con read_file (max_bytes 4194304) y decodificar.
- Ambientes recortados a 12 s. Los números de esta página son los definitivos (los de muestra_efectos.mp3 eran otra cuenta). En el Drive de Ernesto quedan efectos_kit.zip y efectos_resto_1 a 3.zip.
- NO subir los mp3 a este repo (es público).
- SIGUE: lista de descartados, apuntar la librería y la skill a estos efectos, y buscar lo que no trae el paquete (shofar, coro, arpa, órgano, martillazo, piedra que rueda) y las músicas.

### 31 dic 2026 — Efectos que faltaban (Freesound CC0)
- Claude Duet armó la tabla de 34 efectos con 2 opciones cada uno: `audio/efectos_cc0/tabla.csv`. La carpeta de Drive "Efectos CC0" (1mT0rtK63slMmE-4eOJ2z5SMwY2DlJriw) tiene solo la tabla, sin audios.
- Freesound bloquea (403) las descargas automáticas desde el servidor después de unas pocas: NO insistir. Camino: bajarlos con la cuenta de Ernesto (en su Chrome o a mano) y dejarlos en esa carpeta de Drive.
- Licencia comprobada por mí en la página solo en los efectos 1 a 3 (CC0); el resto, según la tabla. Comprobarla al bajar cada uno.
- 31/12 21:35: propuesta a Ernesto la skill con los 347 efectos reales (sección "Efectos reales" + `audio/herramientas/sfx_reales.py`, probado). Los de la tabla CC0 no están incluidos: falta bajarlos. `skill/SKILL.md` = la versión guardada hasta ahora, sin esa sección; volver a copiarla cuando la guarde.

### 31 dic 2026 (21:45) — Efectos desfasados y fuertes: corregido en la librería (falta el OK de Ernesto)
- Causas medidas: (1) `Sfx` arrancaba el archivo en el frame del golpe, pero varios sonidos tardan en sonar (05_whoosh_largo 0,6 s; p_luz 1,4 s); (2) los efectos tenían casi el nivel de la voz; (3) `loudnorm` en una pasada sube los efectos en las pausas de la voz; (4) colas de hasta 5 s.
- Arreglo: `skill/codigo/nivelar.py` (niveles por tipo, 8 a 12 dB por debajo de la voz; ambientes unos 20; recorta colas; escribe `src/qf/sfx_meta.json`) y `Sfx` nuevo en lib.jsx (`at` = frame en que se VE el golpe; `hit` = frame en que una subida llega arriba; tope de vol 0,6).
- Orden: voz -> qf_audio/sfx_lib/sfx_reales -> `python3 nivelar.py` -> render -> `python3 nivelar.py final tmp.mp4 final.mp4` (reemplaza a loudnorm). Sin sfx_meta.json la librería no compila.
- Medido en un render: los golpes caen entre 0 y 80 ms después del frame. Muestra: prueba_sonido.mp4 (prueba_sonido.jsx).
- SIGUE: con su OK, subir al kit `herramientas/lib.jsx.txt` y `herramientas/nivelar.py.txt` y proponer el cambio de la skill.
- 31/12 21:55: Ernesto dijo que la prueba estaba "sobresaturada de efectos" y con ritmo "demasiado rápido". REGLAS NUEVAS (cambian la skill, que pedía un sonido por cada evento y algo nuevo cada 1,5-2,5 s): un efecto solo para lo que de verdad suena en la historia, alrededor de 1 cada 4 s; nada en textos, pops ni cortes; voz a 0,95 con 20 frames de pausa entre frases (más antes de un giro, campo `pausa`); cambio de escena con `Fade`, `Whip` solo por excepción. En lib.jsx los sonidos automáticos de interfaz, barrido y subida quedan callados. Prueba v2 enviada; falta su OK.
- 31/12 22:35: Ernesto pidió volver a sumar sonidos de transición y de íconos "pero no tan alevosos". Nuevos sonidos suaves (los crea sfx_reales.py): `t_suave1`/`t_suave2` en cada cambio de escena, `i_bien` (tilde), `i_mal` (X), `i_aparece` (ícono o personaje); entre 16 y 19 dB por debajo de la voz. Los textos siguen sin sonido. Prueba v3 enviada; falta su OK.
- 31/12 22:50: Ernesto pidió subir un poco el ritmo. Valores nuevos (reemplazan a 0,95 y 20 frames): voz 1,04, pausa 11 frames (0,4 s), 16 antes de un giro, fundido de 12. Prueba v4 enviada; falta su OK.
- 31/12 23:59: Ernesto: "los efectos siguen tapando la voz". Arreglo: (1) REGLA: los efectos fuertes (trueno, espada, impacto) van en la pausa DESPUÉS de la frase, nunca encima de palabras; esa frase lleva `pausa` de 28 a 36 frames; (2) `nivelar.py mezclar` renderiza voz, efectos y música por separado (componentes `Voz`, `Musica` y `Sfx` de lib.jsx + prop `pista`) y baja efectos y música mientras hay voz; reemplaza a `final`; (3) niveles 3 dB más bajos; (4) todo en estéreo, porque Remotion le quitaba 3 dB a la voz mono. Prueba v5 enviada; falta su OK.
- 01/01 00:30: Ernesto: falta dinamismo, pero hablaba de la ATENCIÓN SOSTENIDA QUE DA EL SONIDO, no de la imagen (no tocar la animación por eso). Prueba v6: 4 capas. (1) voz; (2) `Ambiente`: sonido del lugar, cambia en cada corte; (3) `Musica` por tramos: crece (`sube`), se corta en seco antes del momento clave y vuelve otra distinta; (4) pocos acentos, en los huecos entre frases. El compresor de `mezclar` ahora es más suave: con v5 los efectos desaparecían bajo la voz (40 dB abajo) y quedaba plano; objetivo: ~20 dB bajo la voz y nunca menos de ~10. Falta su OK.
- 01/01 01:00: Ernesto: "sigue raro, no hay transiciones". Se dejó de ajustar a ciegas: se MIDIÓ el short de referencia que él subió (90 s) y Gemini (analyze_media, gratis) escuchó 2 shorts de QuantumFracture. REGLAS MEDIDAS, reemplazan a las anteriores: (1) voz casi sin pausas: solo 4 huecos de más de 0,25 s en 90 s → `GAP` 4 frames, sin `pausa`; (2) música con pulso (unos 95-135 bpm), constante de punta a punta, sin cortes → `default` con `desde={301}`; (3) SIN sonido ambiente; (4) un efecto cada ~5 s, pegado a un objeto que se ve, suave o parejo con la voz; (5) transiciones: empuje de la escena entera con desenfoque (~0,45 s, componente `Empuje` + `t_barrido1/2/3`) o corte seco; nunca fundido cruzado. Comparar siempre con la referencia antes de mandar una prueba. Prueba v7.
- Nivel medido en la referencia: la base (música) queda ~18 dB debajo de la voz; barridos claramente audibles (NIVEL barrido -21, música vol 0.4).
- 01/01 01:00: Ernesto: los efectos buenos (espadas, trueno, tilde) "le daban vida al video" y habían quedado muy bajos. REGLA: los efectos PROTAGONISTAS (trueno, espadas, golpe de luz, tilde) van fuertes (vol 0.5, unos 8 dB debajo de la voz) y caen apenas termina la frase, con una `pausa` corta (16 a 34 frames) donde la música sigue. Los secundarios (pop, barrido, X) pueden ir sobre la voz, más bajos. Nunca bajar todo parejo. Prueba v8.
- 01/01 01:00: **v8 APROBADA** ("mucho mejor"). No hacer más pruebas de sonido. Cargado al kit: lib.jsx, nivelar.py, vo_beats.py, sfx_reales.py y el ejemplo prueba_sonido. Falta el cambio de la skill: Ernesto quiere sumar "2 cosas más" y todavía no dijo cuáles.
- 01/01 01:10: Ernesto pidió para la skill: animaciones e interacciones CREATIVAS y efectos de sonido variados; "no quiero que sea todo repetitivo". Propuesta enviada (sección "Creatividad y variedad" + reglas de mezcla v8); falta saber si la guardó.

## Registro de variedad (leer antes de cada video; no repetir lo de los últimos tres)
| Video | Interacciones | Transiciones | Efectos protagonistas |
|---|---|---|---|
- 01/01 01:20: VOZ. Ernesto quiere que la genere Claude con el modelo de Voicebox (Qwen3-TTS; en Multiagent Core: `speak` + `get_media`) y estandarizarla para que salga siempre igual. Causa de que varíe (leído en `tools/tts/beats.py` de multiagent-core): no se fija la semilla, cada frase sale en otra máquina y la muestra es de charla (59 s, dos grabaciones unidas). PROPUESTA sin aplicar: una muestra maestra fija de 10-15 s en tono de narrador, semilla y parámetros fijos, y control automático por frase (tono, velocidad, volumen; rehacer la que se aparte). Falta que elija qué voz y autorice tocar Multiagent Core. Prueba `voz-9661798e-8bd1` seguía en curso a los 16 min.
- 01/01 02:45: VOZ: Ernesto eligió una voz INVENTADA que se mantenga siempre la misma. Se hace en ESTE repo (no se toca Multiagent Core): `voz/generar.py` + `.github/workflows/voz.yml`. Subir un `voz/pedidos/<nombre>.json` dispara la generación; el resultado queda en la rama `voz-salida`, carpeta `<nombre>`. Paso 1: 6 candidatas (`candidatas1`). Paso 2: la elegida se guarda como `voz/maestra.wav` + `.txt` y todo se clona desde ahí con semilla fija.
- 01/01 03:30: seis voces candidatas enviadas a Ernesto (`voz/candidatas/voz_1..6.wav`, descripciones y semillas en `voz/pedidos/candidatas2.json`, en el mismo orden a..f). Falta que elija. Tarda entre 3 y 15 min por tanda en GitHub, gratis y sin la PC.
- 01/01 04:00: Ernesto eligió la **Voz 2** (hombre, 35, grave, documental). Queda fija en `voz/maestra.wav` + `voz/maestra.txt`: NO reemplazar ni regenerar. Semilla 22.
- 01/01 04:25: voz maestra comprobada: 6 frases en 6 máquinas, entre 107 y 119 Hz (maestra 115), todas al primer intento. Versiones fijadas en `voz.yml`: no actualizarlas, podrían cambiar la voz. Uso: pedido `{"modo":"narrar","voz":"maestra","semilla":22,"maquinas":6,"beats":[...]}` en `voz/pedidos/<video>.json`, push, esperar el check `juntar`, traer la rama `voz-salida` y `vo_beats.py beats.json tl.json <carpeta>`.
- 01/01 13:10: Ernesto: un video de prueba hecho en otro chat salió casi sin efectos, solo los de transición. CAUSA: `SndAt` callaba tipos enteros (interfaz, subida, ícono...) y con eso también los sonidos buenos de los objetos; la skill decía "a mano" y nada avisaba si faltaban. ARREGLO: (1) los componentes vuelven a sonar solos, salvo pop, clic, barrido y zoom (`MUDOS` en lib.jsx); (2) `python3 nivelar.py revisar <bundle> <Id>` escucha los efectos sin los barridos y marca todo tramo de más de 6 s vacío; `mezclar` lo corre primero y NO entrega si faltan.
- 01/01 14:00: Ernesto pidió "un toque de más énfasis" en la voz. Candidata enviada (`Voz con mas enfasis.mp3`): misma voz, con `voz/maestra_b` (toma más expresiva clonada de `maestra`) y eligiendo entre 4 tomas por frase la más expresiva que no se aparte 2 semitonos de la maestra. `maestra` NO se tocó. Falta su OK; recién ahí: volver automático el elegir toma en `generar.py`, kit y skill.
- 01/01 14:30: Ernesto: (1) no quiere siempre el mismo sonido en las transiciones; (2) a los personajes les falta carisma y expresividad, y ya teníamos emociones; (3) se usa poco el catálogo de animaciones. CAUSA: todo eso estaba en la skill como recomendación y pedía combinar 4 o 5 piezas a mano. ARREGLO: `Actor` en lib.jsx (reemplaza a `Figure` para todo personaje: 18 emociones con 2 o 3 variantes, respira, camina, reacciona; `sobrio` para Jesús y escenas solemnes); 11 sonidos de transición nuevos (`t_pagina`, `t_tela`, `t_piedra`...); `variedad.py`, que corre dentro de `nivelar.py mezclar` y NO entrega si hay figuras quietas, poco catálogo, o sonidos de transición repetidos. `mezclar` ahora pide también el jsx.
- 01/01 16:00: Ernesto: a la voz le falta "entonación más similar a como hacen los influencers en los shorts explicativos". MEDIDO en QuantumFracture (Gemini + análisis): sube al final de cada parte y baja solo al cerrar la idea, 175-190 palabras/min, sin silencios de más de 0,3 s, gancho afirmativo, palabras clave marcadas. CAUSA: generar cada frase suelta hace que todas terminen bajando. ARREGLO en `voz/generar.py`: `"bloques": [["b1","b2","b3"],...]` dice varias frases de corrido y después las parte por palabras; 4 tomas, elige sola la más expresiva que no cambie de tono. Voz `maestra_b`. Descartado: inventar otra voz con estilo influencer o mezclar timbres (parecido 0,70, otra persona e inestable). Enviado `Voz estilo short.mp3` (tempo 1,07); falta su OK.
- 01/01 15:50: Ernesto aprobó el tono nuevo y pidió (1) que la ESCRITURA del guion siga ese tono y énfasis, (2) RECORTES de edición entre oración y oración. Hecho: voz por defecto `maestra_b` en `bloques` de 2 o 3 frases con `tomas` 4; `vo_beats.py` recorta el aire (GAP 1 frame, puntas de 0,04 y 0,10 s, pausas internas a 0,14 s) y va a TEMPO 0,95 (unas 195 palabras por minuto). Las reglas de guion de Ernesto siguen mandando (no dramatizar, responder el gancho de entrada, citar). Las pausas para efectos protagonistas bajan a 10-18 frames y como mucho 4 por video.
- 01/01 16:10: Ernesto: voz y tono "muchísimo mejor". Dos correcciones de guion: (1) después de la pregunta del gancho NO va "Sí": entra directo la explicación; (2) la pregunta final no sonaba a pregunta (medido: bajaba 4,6 semitonos). Regla: la pregunta de cierre se escribe de las que se contestan con sí o no ("¿Sabés por qué, si...?"), que suben; las de "¿por qué...?" solas bajan. `generar.py` ahora mide si las preguntas suben y lo usa para elegir la toma.
- 01/01 16:05: Ernesto pidió sacar del repo el guion, los pedidos y los audios de ese video: eran solo pruebas. No retomarlo ni usarlo de ejemplo. Lo que queda son las reglas de voz y de escritura.
- 01/01 17:00: CALIDAD (idea de Ernesto, por los juegos hechos con Claude: texturas, iluminación, realismo). Prueba de la misma escena en `pruebas/calidad/`: A = `luz.jsx` (filtros de luz, tela, sombra y revelado sobre las figuras actuales) y B = `tres.jsx` (personajes en 3D con three.js y @remotion/three: tela con pliegues, metal, escamas, sombra real, misma figura blanca sin cara). Render con `--gl=swangle`. Tiempos para 30 cuadros en esta máquina: hoy 9 s, A 42 s, B 117 s. Enviadas las imágenes; falta que elija. El kit y la skill NO se tocaron.

## Realismo en 2D, musica por escena y emociones (1/1/2027)
- **Ernesto descarto el 3D**; aprobo luz y textura en 2D ("me gusta asi"). `skill/codigo/luz.jsx`: `EscenaViva` junta todo (fondo en profundidad, luz del lugar, tela con inercia, sombras, polvo, lluvia).
- Cada fondo necesita su mapa: `profundidad.py <fondos> public/profundidad` (modelo de GitHub, 1,3 s por fondo). Texturas en `skill/codigo/texturas` -> `public/texturas`.
- El lienzo del fondo va DENTRO de `Cine` (si no, las luces no lo tocan). Renderizar con `--concurrency=1`: es mas rapido que 2 (1,3 s por cuadro).
- **Pedidos suyos:** jerarquia voz > efectos > musica (lo hace `nivelar.py`: la musica se agacha cuando suena un efecto; referencia: voz -19, efectos -26, musica -38 dB); musica que cambia con la escena (`Banda`); sonido propio por emocion (`SND_EMO`); NO forzar expresiones: `calma`, `habla`, `escucha`, `mira` son lo normal.
- Musica: 50 temas propios (25 climas x 2) hechos con ACE-Step 1.5 (MIT) por `.github/workflows/musica.yml`; estan en la rama `musica-salida` (catalogo1, 2 y 3) y la ficha en `musica/musica.json`. Los epicos y alegres de catalogo1/2 sonaban pop: se usan los de catalogo3.
- Ya esta en el kit y propuesto en la skill. Musica en artifact aparte: "Kit de shorts — música" (`71e3ee77-148c-4e9b-a4c4-b7cdfa0591d5`).

## REGLA DE CONTENIDO (Ernesto, 1/1/2027) - manda sobre todo lo demas del guion
- **La IA nunca escribe una enseñanza, sermon, reflexion ni aplicacion de la Palabra de Dios.** Le parece mal pedirselo a una IA.
- Un guion hecho por la IA es SOLO sobre (a) hechos biblicos (o de la historia de la iglesia), o (b) interpretaciones que ya existen: de la iglesia, una denominacion, un teologo o un comentarista, con su fuente.
- Si el guion lo escribe el, puede enseñar lo que quiera: la IA no le agrega doctrina.

## Miniaturas (1/1/2027, Ernesto eligio el estilo A)
- Pidio miniaturas muy llamativas y con regularidad para que le den estetica al canal. `skill/codigo/miniatura.jsx` (`Miniatura`) y ejemplos en `mini_demo.jsx`.
- Fijo en todas: 1080x1920, marco y color por serie (`SERIES`), etiqueta de serie, titulo de 2 renglones en Anton con el segundo en un recuadro, un personaje grande, todo dentro del 4:5 central. Fondo real del tema (el estilo B, de color plano con disco y rayos, quedo descartado). Interpretaciones enfrentadas: dos personajes del mismo tamaño (`rival`).
- YouTube deja subir miniatura propia en Shorts solo a algunas cuentas (empezo por el Programa de Partners); si no, se elige un cuadro del video: meter la miniatura en los ultimos cuadros.

## Tres plataformas, registro y preguntas (1/1/2027)
- Por cada tema, TRES videos distintos: YouTube (45-75 s, completo), TikTok (61-75 s, arranca por el dato fuerte), Instagram (30-45 s, una sola idea). Ernesto no quiere el mismo video repetido en las tres. Misma miniatura base en las tres.
- Cada uno con titulo, descripcion, hashtags y comentario para fijar propios.
- Registro: artifact "Kit de shorts — registro". Es la lista de temas hechos y propuestos, preguntas abiertas y series. Leerlo ANTES de proponer un tema y actualizarlo al entregar.
- La pregunta final es muy importante: tiene que abrir un tema interesante por si mismo; en una serie, el siguiente de la serie.
- Enlaces pregunta -> respuesta: YouTube "Video relacionado"; Instagram "Vincular un reel"; TikTok respuesta en video al comentario fijado + playlist.
- Titulo y hook (1/1/2027): NO salen del registro ni de plantillas del kit. En cada tema se investiga que funciona y se eligen pensando en clic y retencion. Los titulos del registro son nombres de trabajo.
- Series: se pueden proponer enteras. La miniatura lleva nombre de la serie + numero a secas (`saga={['Nombre', 3]}`), nunca el total, porque Ernesto puede querer ampliarla. El numero de un video entregado no cambia.
- **Ernesto decide los temas (1/1/2027).** El registro quedo vacio, para probar todo el proceso desde cero. Nada entra al registro sin su OK. Mas adelante se piensan juntos propuestas de videos o series.
- **Conexion final ANTES de hacer el video:** Claude siempre propone con que conectar el cierre y Ernesto elige una opcion o da la suya. Sin esa eleccion no hay guion, voz ni render. Opciones validas, sin orden fijo: propuestas del registro, videos de una serie que ya responden esa pregunta, videos ya subidos. Solo si no hay nada que encaje, un tema nuevo.
- **Un solo artifact a la vista (1/1/2027):** Ernesto se quejo de tener tantos. El kit principal (`2bbe2452`) muestra todo en pestañas: Registro, Fondos, Musica y Efectos se ven adentro como incrustados (`embed`, contrato 0.2.114). Los archivos siguen en sus artifacts (limite de 512 por artifact), guardados en la carpeta "Kit de shorts - partes". No crear otro artifact suelto para los shorts: sumar una pestaña. En `index.html`, las secciones van a su pestaña segun como empieza su titulo.
- **Kit sin incrustados (1/1/2027, 23:40):** los `embed` y los links a otros artifacts daban error en el celular de Ernesto. Ahora todo es contenido propio del kit: registro en la base de datos del kit principal (`2bbe2452`, coleccion `temas`; el artifact viejo del registro solo tiene un aviso), fondos como assets (`kit/fondos_blob.json`: ruta -> id, se ven en `/_blob/<id>`), musica y efectos como muestras livianas en `audio/*.json`. Los originales para producir siguen en sus artifacts. La pagina tiene 469 archivos de 512.
- **Vista previa antes de renderizar:** `previa.py` hace un video con la voz real y una imagen fija por frase, mas una lamina numerada. Ernesto corrige sobre eso.
- **Subtitulos siempre:** `subtitulos.py` + `Subtitulos` (letra Anton y recuadro del color de la serie, como las miniaturas). Campo `sub` en los beats, palabra clave entre asteriscos.
- **Subtitulos discretos (1/1/2027, 23:55):** Ernesto pidio que fueran menos invasivos. Un solo renglon, 56 px, al pie (y 1530), sin recuadro ni rebote; la clave solo cambia de color.

## Identidad del canal (2/1/2027)
- **Nombre: "Siervo Sin Nombre"** (idea de Ernesto). Falta que revise si el usuario esta libre en YouTube, TikTok e Instagram.
- **Logo elegido:** cruz con un amanecer sobre el mar adentro, paloma blanca de luz en el cruce y hombre arrodillado al pie, fondo azul oscuro. Representa la gracia de Dios sobre un pecador. Hecho en Gemini, trazos simples.
- **Nombre en el logo:** curvo al pie, adentro del circulo, letra Josefin Sans 600 en blanco, mayusculas espaciadas. Descartadas: Montserrat crema, Cinzel, Quicksand, Oswald, Marcellus, Poppins.
- **Version para Instagram:** el mismo logo con un aro que parece historia. Ernesto rechazo el degrade dorado-coral y el margen azul por afuera ("no parece una historia"). Actual: aro hasta el borde (radio 492 a 540), degrade amarillo #FFD25E - naranja #FF8A2B - rojo rosado #F23A5E - magenta #CF2A9A - violeta #8E36D0 de abajo izquierda a arriba derecha. Sin linea de separacion: Ernesto pidio sacar el marco azul, el logo llega hasta el aro. Elegido.
- **Banner de YouTube** (2560x1440): simbolo a la izquierda y nombre a la derecha, todo dentro del centro seguro de 1546x423. La bajada "Historia de la Biblia y de la iglesia" la propuso Claude; falta el OK de Ernesto.
- **Logos en el kit (2/1/2027, pedido de Ernesto):** pestaña Canal, archivos `canal/logo_perfil.png` (YouTube y TikTok), `canal/logo_instagram.png` (con aro) y `canal/logo_simbolo.png` (sin nombre, para videos y miniaturas); figuran en `catalogo.json`. El banner no esta en el kit. Kit con 475 archivos de 512. `kit/index.html` se edito a mano despues de `armar.py`: partir de la pagina viva, no regenerarla.

## CRITERIO DE SONIDO, EMOCIONES Y ACCIONES (Ernesto, 2/1/2027) - reemplaza reglas anteriores
- Ernesto rechazo los tres videos de Protoevangelio: efectos y musica sin criterio, desfasados, emociones sin motivo, hilo malo en Instagram, acciones a medias (tela que no cae, serpiente aplastada sin pie).
- Causas encontradas: se alineaba el comienzo del audio y no su punto fuerte; acciones puestas "por la mitad de la frase"; cada emocion y cada componente sonaba solo; el control exigia cantidades minimas (un efecto cada 6 s, 2 a 5 musicas).
- Ahora: `skill/codigo/acciones.py` ata cada accion a una palabra y la imagen usa el mismo frame que el sonido. Cada efecto dice que objeto lo produce (`fuente`), si no, silencio. 5 a 8 efectos. Una musica, o dos con un solo cambio en el giro. Emociones y componentes mudos. `voz/generar.py` mide los tiempos por palabra (`<id>_pal.json`). `nivelar.py revisar` mide el desfase real (tope 70 ms).
- Herramientas ya en el kit; cambio de la skill propuesto (falta que lo guarde).
- Instagram rehecho en `videos/protoevangelio/instagram2/` (voz `protoevangelio_ig2`), enviado: FALTA SU OK. Recien con ese OK se rehacen YouTube y TikTok con el mismo metodo. Errores a corregir ahi: pie colgado 7 s y pantalla vacia (YouTube), cruces cuando dice "resucita" y sombra de serpiente sin cabeza (TikTok), subtitulos ilegibles sobre pergamino.
- Los videos viejos de YouTube y TikTok no se publican.

## Video Protoevangelio (Génesis 3:15) - ENTREGADO, FALTA EL OK FINAL DE ERNESTO (2/1/2027)
- Es protestante: el video es objetivo, pero nunca desde una perspectiva católica. Interpretaciones de Lutero, Calvino e Ireneo; María aparece solo como dato del cuadro y de la pregunta final.
- Final elegido: la letra que cambió "él" por "ella" (video siguiente, propuesto en el registro). Video suelto, no serie.
- Voz en la rama `voz-salida`, carpeta `protoevangelio1`. Código en `videos/protoevangelio/`: `proto_comun.jsx` (personajes, armado, miniatura) y un archivo por plataforma, porque `variedad.py` controla por archivo.
- Registro en `listo` con textos y miniatura. Faltan los links, que los pega él.
- CUANDO APRUEBE EL FINAL, guardar en el kit: Serpiente, Pie, Cuadro, Grieta, Fruto, Hilo, Hoja, Tallado, Haz, Temblor, ropa `leaves`.
- Usado (no repetir en los próximos tres): pie que aplasta, grieta que separa, árbol genealógico que se apaga, hilo entre siglos, cadena que se rompe, tela que cae del cuadro, letra que se cae. Transiciones: Iris, PageFlip, ZoomFrom, InkSpread, LightLeak, Shatter, DiagonalWipe, PaperTear, DoorsOpen, CardSlide. Música: misterio, tension, explicacion, revelacion, intriga, intriga2, peligro, explicacion2, esperanza, misterio2, tension2, esperanza2, explicacion_calida. Miniatura: Eva con `handsHead`, fondo Edén.
- Render real: 24 min Instagram, 34 YouTube, 49 TikTok. `nivelar.py`: con otro render en paralelo da timeout; se arregló con `--timeout=180000` y `--concurrency=1`.
- Efectos: se sacaron todos los sintetizados. `Actor` ahora saltea los sonidos de emoción que no tienen grabación real.
- Fondos con defecto en el kit: `golgota_tres_cruces` tiene huellas de neumático (corregido solo en este video); `cueva_estudio_jeronimo` son dos imágenes pegadas.
