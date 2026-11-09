# Guía de estilo de vídeo · b1nary (v1, 6 nov 2026)
La mantiene el departamento de Estilo con lo que le pasa Referentes. Es lo que recibe Edición y contra lo que revisa Auditoría.

## Referentes analizados (Referentes, 6 nov)
| Reel | Visitas | Qué copiamos |
|---|---|---|
| @orlor.music "emotional schranz." | 206 K (76x su media) | Plano fijo, una sola frase en minúsculas, blanca, centrada, sin animación. La etiqueta de género hace de gancho |
| @djedveto "Playing for free 😐" | 1,2 M (89x) | Etiqueta negra redondeada con texto blanco que cambia de golpe al compás. Situaciones con las que la gente se identifica |
| @slmt_music "When she asks you to cook with her" | 1,8 M (84x) | Ángulo de pareja. Gancho arriba todo el vídeo y notas pequeñas sincronizadas con lo que pasa en la mesa |
| @luc.espi "this is what the last hour should sound like" | 34 K (26x) | Frase en minúsculas en el tercio superior, toma única de unos 21 s |

Conclusión: en el nicho DJ, lo que funciona es sobrio. Toma continua, texto pequeño y limpio, sin transiciones aparatosas. Los reels duran entre 21 y 41 s.

## Reglas para Edición
- Duración: 20-30 s. Empezar en un drop o con el bombo ya sonando. Si hay un break, terminar en la vuelta del bombo.
- Imagen: 9:16, con el plano lo más grande posible (manos y mixer). Zoom lento del 6 % durante todo el clip. Fondo desenfocado solo para rellenar.
- Tipografía: Inter SemiBold, en minúsculas, blanca y con sombra suave. Va en el tercio superior, fuera de la zona de la cabecera de IG (y > 220 px).
- Animación del texto: entra con un fundido de 0,18 s o cambia de golpe, siempre en el límite de un compás (1,92 s a 125 BPM). Nada de rebotes ni efectos de colores.
- Formato "situaciones": etiqueta negra redondeada abajo, sobre la imagen, y frase fija arriba.
- Marca: "b1nary" en JetBrains Mono, pequeña, debajo del plano.
- Audio: −12/−14 LUFS, con fundido de salida de 0,7 s.
- Género: no poner en texto ni en hashtags un género que no sea el que suena (comprobar el BPM y el carácter del tema). Nunca "techno industrial".

## Herramientas (Estilo, 6 nov)
- Ahora: ffmpeg + Pillow (script en b1nary/edicion/render2.py y especificación en spec.json).
- Plugins del directorio que se pueden añadir si se quiere más animación: Remotion (captions animados y motion graphics), Motion Reel (montaje a ritmo de beat y bucle de crítica), IT Reelsmaker (subtítulos y gráficos para reels) y FontHound (elegir tipografías a ojo). No hacen falta para el estilo actual.

## Checklist de Auditoría (se repite hasta que todo pase)
1. ¿El primer fotograma ya tiene gancho y suena el bombo?
2. ¿El texto se lee, queda fuera de la cabecera y no toca el borde del plano?
3. ¿Los cambios de texto caen en el compás?
4. ¿El género del texto y de los hashtags coincide con lo que suena?
5. ¿Dura entre 20 y 30 s y acaba limpio (sin corte a mitad de break)?
6. ¿Loudness entre −12 y −14 LUFS?
7. ¿Se nota el estilo de los referentes, sin adornos genéricos de plantilla?

## Decisión de Rubén (6 nov): estilo oficial = glitch binario
La tipografía del v2 (Inter, minúsculas) se descartó por pobre. Estilo actual: Space Mono Bold ~92 px, MAYÚSCULAS, se escribe solo (typewriter) con cursor, letras al azar en amarillo (#FFDD00, ~28 %), copia rojo/cian en cada golpe del bombo, lluvia de 0 y 1 arriba, grano y viñeta. Cierre: logo B1R (b1nary/branding/logo-b1r.jpg) con fundido los últimos 2,2 s. Script: b1nary/edicion/render3.py + spec.json. Los textos largos se parten en líneas de 16-18 caracteres.

## Etiquetas (regla de Rubén, 2026-11-06)
SIEMPRE etiquetar a @n0r3mors3 y @v3tyalda_bea. Reels: en el caption (@menciones) y en pantalla. Stories (Windsor no admite sticker de mención): rótulo amarillo grabado en la imagen "@n0r3mors3 · @v3tyalda_bea" bajo el vídeo (y ≈1478-1530).
