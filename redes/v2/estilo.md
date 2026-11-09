# Estilo v2 de nØr3mors3 · "CABINA ROJA" (6 nov 2026)
Identidad propia de nØr3mors3. No comparte nada con b1nary (Space Mono, amarillo, 0/1, glitch): aquí manda el rojo del punto de S[🔴]LO sobre negro y hueso.

## Por qué cambia
Los reels de lanzamiento repetidos decaen y lo que mejor rinde es lo crudo de cabina con sonido original (cabina 413 reproducciones, creadora hablando a cámara 17-18K frente a carteles 2-7K). El nuevo aire quita lo "plantilla" y deja que mande la sala, con un texto contundente y una marca reconocible.

## Reglas visuales
- **Texto** (decidido por Rubén, 6 nov: Anton animada): Anton 190 px, MAYÚSCULAS, alineado a la izquierda (margen 60-78 px), 2-3 líneas cortas, en el tercio central (y ≈ 800-1250), nunca bajo la zona de la interfaz (y > 1560).
- **Efectos de texto**: cada línea entra con rebote, escala y desenfoque de movimiento (0,3 s, líneas escalonadas); cortes en tira horizontal al entrar y cada 4 compases; pulso de escala y vibración en cada golpe (130 BPM por defecto, ajustar con "bpm"); la losa roja se barre de izquierda a derecha.
- **Dos tipos de frase**: blanco hueso con borde negro (la idea) y **losa roja con texto blanco** (la frase de golpe, una por vídeo). Corte en seco, sin fundidos ni rebotes.
- **Una frase cada 2-3 s**, y cada cambio cae en el compás o en un golpe.
- **Marca fija arriba a la izquierda**: "nØr3mors3 · Madrid", y debajo un punto rojo REC parpadeante con el contador de segundos (como una cámara de cabina). Reconocible sin logotipo.
- **Look**: contraste alto, algo menos de saturación, grano fino, viñeta y zoom lento del 6 %. Plano lo más cerrado posible (manos, mixer, público).
- **Audio**: siempre el sonido original de la sala, −13 LUFS, fundido de salida de 0,7 s.
- **Duración**: variable (8 s a 1:30, ver Montaje), arranca en el golpe. Primer fotograma con gancho.
- **Escribir**: S[🔴]LO con el punto rojo (en vídeo "S●LO"), nunca "techno industrial", yAgo con sensibilidad.
- **Cierre opcional** (últimos 2 s): frase corta + "nØr3mors3".

## Montaje (Rubén, 6 nov; actualizado 9 nov): cortes al compás, más largos, con transición
- Se monta siempre con cortes mezclando los vídeos disponibles donde sale Rubén, nunca un vídeo entero suelto.
- **Duración variable** (9 nov): no todos a 15 s. Alterna cortos (8-15 s), medios (25-45 s) y largos (hasta 1:30). Los nichos que rinden duran 35-130 s (@solomun 46 s, @spawndaemon 59 s, @gryffin 45 s). Elegir la duración según el material y la idea, y variar de un reel a otro.
- **Cortes menos cortos** (9 nov): 1,5-3 s por plano (cada 4 compases a 130 BPM, ≈3,7 s, o cada 2, ≈1,8 s), con algún plano de 1 s solo para el golpe. Los referentes miden de media 1,5-2,1 s por clip. Dejar de usar 0,9 s.
- **Transición visible entre fragmentos** (9 nov), siempre en el compás. Catálogo auditado (vidIQ, 9 nov): corte en seco (lo más habitual), whip pan con desenfoque de movimiento, destello/light leak (blanco o rojo), zoom punch o speed ramp al golpe, caída a negro 1-2 fotogramas antes de volver al DJ, y whiteout en el drop. Regla: mínimo una transición no seca cada 3-4 cortes, ≤ 0,25 s, y el destello rojo (#E50914) como firma Cabina Roja. Remotion: TransitionSeries con slide/flash o escalado rápido.
- **Audio** (9 nov): un solo audio continuo y sin cortes. En "Espera al golpe" y "Pongo este tema en Specka y pasa esto" se usa el audio del primer fragmento durante TODO el reel, sincronizado con el texto (la cuenta atrás y el golpe caen donde cae el golpe del audio). El resto, audio original de la sala.
- Texto: en TikTok/IG referentes, el gancho cambia cada 8-10 s ("watch how quickly this escalates…" → "here we go…") y se quita en el drop. Aplicarlo en los largos.
- Ejemplo: `reels/cortes-rapidos-specka.mp4` (versión antigua de 0,9 s).

## Referentes (8 nov 2026, vidIQ, últimos 14 días)
Datos: 5 reels de IG y 5 TikToks de DJ en cabina que superan su media (de 3,6x a 299x). Casi todos son cortes rápidos al compás sin vídeo entero, y el sonido de club sin voz de DJ encima.
- @maddixmusic (IG, 7,7x, 854K): DJ de frente con manos arriba y corte a plano general de pista; cortes sincronizados al pulso, loop. Confirma el montaje de cortes rápidos.
- @konstantin_solopchenko (IG, 261x, 4,4M) y @k.soul.music (TikTok, 286x, 1,1M): texto "wait for the drop" con cuenta atrás hasta el golpe. Es nuestro formato "Espera al golpe".
- @yousukeyukimatsu (IG, 200x, 848K): plano lateral en cabina + zoom y cambio de ángulo en el primer segundo, sonido a todo volumen desde el segundo 0.
- @silviagdj (TikTok, 90x, 14 s): texto de situación en pantalla ("solo unos pocos se emocionan cuando suena esta intro") sobre cabina.
Ajustes que los datos justifican (sin cambiar Cabina Roja):
1. Alternar cada 2 beats plano de cabina con plano ancho de pista (no solo cabina).
2. Gancho de texto en el primer segundo, una sola frase de situación o cuenta atrás.
3. Loop: terminar en el mismo plano con el que se empieza.
4. Duración 14-15 s para reels y stories. No copiar el glitch/amarillo de b1nary.

## Tipos de reel
1. **Espera al golpe** (cabina, el gancho es el drop).
2. **Situación** (público/móvil pidiendo tema): frase en losa roja.
3. **Fecha** (cartel o "esta noche"): fecha y sala en blanco, colectivo en losa roja.

## Herramienta
`/mnt/project-files/redes/v2/edicion/render_v3.py` (ffmpeg + Pillow, fuentes en redes/v2/fuentes; render_v2.py queda como versión antigua sin animación). Ejemplo: `demo-reel-cabina-roja.mp4`. Skills de Remotion (remotion:remotion-best-practices; añadidas el 9 nov a petición de Rubén): para animaciones que render_v3.py no da (transiciones, textos en movimiento, capas). Misma identidad Cabina Roja y mismas reglas de montaje (cortes rápidos al compás); se audita igual. Para fotos: edicion/fotos.py.
Manual del montaje con Remotion (transiciones en el compás, audio continuo, tamaño < 6,3 MB, scripts y lecciones): `redes/v2/edicion/remotion-reels/MANUAL.md`.

## Checklist de Auditoría (se repite hasta que todo pasa)
1. ¿Primer fotograma con gancho y el golpe suena ya?
2. ¿Texto legible sobre la luz de la sala, fuera de la cabecera de IG (y > 232 + marca) y del borde?
3. ¿Una sola losa roja, los cambios caen en el compás y los efectos no tapan la lectura (el texto queda quieto al menos 1,5 s)?
4. ¿Suena el original de la sala y está a −12/−14 LUFS?
5. ¿Dura ≤ 15 s y acaba limpio?
6. ¿S[🔴]LO con punto rojo, sin "industrial", nada sensible de yAgo?
7. ¿Se reconoce como nØr3mors3 (rojo, hueso, REC) y no como b1nary ni plantilla genérica?
