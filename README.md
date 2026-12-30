# ANIMACION-

Shorts animados (1080×1920, 30 fps) de historia cristiana, de Génesis a hoy, con figuras blancas sin cara. Se hacen con Remotion, voz Kokoro (borrador) y ElevenLabs (final). Este repo existe para que Claude retome el trabajo leyendo el grafo (Graphify) en vez de releer chats enteros.

## Estructura

- `skill/SKILL.md`: la skill `shorts-figuras-blancas` completa (flujo, estilo, reglas, componentes, recetas de personajes).
- `skill/SETUP.md`: cómo instalar el entorno en una máquina nueva.
- `skill/codigo/`:
  - `lib.jsx`: librería de componentes, personajes, ropa, transiciones, ambientes y escenas bíblicas.
  - `sfx_lib.py` y `qf_audio.py`: efectos y música sintetizados.
  - `vo_beats.py`: voz por beat y línea de tiempo.
  - `fit_assets.py` y `fit_acc.py`: encaje de tocados y accesorios en foto.
  - `split_sheets.py` y `clean_white.py`: recorte de las hojas 3×3 de Gemini.
  - `catalogo_anim.py`: catálogo de animaciones.
- `catalogo/INDICE.md`: una línea por recurso (fondos, objetos, tocados, accesorios), la lista de componentes y la lista de animaciones.
- `catalogo/catalogo.json`: ficha de cada pieza (tipo, categoría, ruta, usos).
- `videos/video-NN-tema/`: cada video con su `.jsx`, `beats.json` y línea de tiempo.

## Dónde están los archivos pesados (no van en el repo)

- Kit principal (artifact `2bbe2452-aa04-4a44-9a2f-1027cf5de8cf`): https://claude.ai/artifact/6QHnKUQGhyQ6g8fabpcgia
  - Tiene animaciones, sonidos, tocados, accesorios y objetos.
  - Límite de 512 archivos (hoy tiene ~400).
- Kit de fondos (artifact `53039076-bf08-4c01-80cb-b6698a7a0c50`): https://claude.ai/artifact/BFZ5ASfeszN4SchbtxGsvX
  - 127 fondos de 1080×1920.
- Planilla de faltantes (Sheets `6430d70f-8dde-4674-b61f-45821a5c3d3c`, nodo `b8641322-f6f1`): https://claude.ai/artifact/DNaMi11mVo1HaygnGwEYZR
  - Hojas: Resumen, Prompts Gemini (200 prompts), Faltantes (502) y Personajes (506).

## Reparto de tareas

- Claude pide las imágenes a Gemini con Multiagent Core (PC de Ernesto prendida), las procesa y las carga cuando Ernesto las aprueba. También hace todo lo que es código.
- Ernesto consigue la música y los efectos (YouTube Audio Library).

## Estado actual (29 de diciembre de 2026)

- **Kit:** 212 fondos (en su propio artifact), 267 objetos, 68 tocados y 42 accesorios. Todo lo pedido a Gemini está cargado.
- **Pendientes:**
  - encajar en la figura 18 tocados y 19 accesorios (`ajustado: false` en `catalogo.json`); el gorro de Zuinglio vino con pelo y hay que pedirlo de nuevo;
  - reemplazar efectos y músicas sintetizados por grabaciones reales;
  - el kit principal tiene 498 de 512 archivos: dividirlo antes de sumar más de 14.
- **Zacarías:** era solo una prueba, cerrado.
- El detalle está en `ESTADO.md`.

## Reglas del canal

- **Versículos:** cuando se menciona un versículo, se cita, con el texto en pantalla (pergamino con `InkText`) y leído por la voz. No alcanza con la referencia.
- **Fondos:**
  - sepia: por defecto, para explicar;
  - pergamino: versículos;
  - mapa: geografía;
  - espacio: recursos modernos y personajes contemporáneos;
  - cálido: ubicar la historia y presentar personajes.
  - No se usan el azul ni el pizarrón.
- **Presentar un personaje:** sin objetos en la mano, saludando, con `LowerThird`.
- **Personajes históricos:** tienen que ser representativos.
- **Dios:** nunca se muestra como figura humana.
- **Temas doctrinales:** presentar cada postura con justicia.
- **Recursos nuevos:** se guardan en el kit solo cuando el video se aprueba como final.
- **Transiciones:** cortas (8–14 frames), sin repetir la misma dos veces seguidas.
