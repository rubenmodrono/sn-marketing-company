# Equipo de redes de b1nary (@b1nary.muzik.es)

Proyecto de Rubén y su pareja. Independiente de nØr3mors3: marca, textos, calendario y archivos propios en /mnt/project-files/b1nary/. No se cruzan contenidos ni hashtags con nØr3mors3 salvo que Rubén lo pida.

## Set completo
Mixcloud B1NARY-002: https://www.mixcloud.com/b1narymuzikes/b11nary-002/ (3 h 01 min, progressive/melodic house, melodic trance, melodic techno). Confirma el género: progressive/melódico.

## Quiénes son
Dúo DJ formado por una pareja en la vida real: Rubén (@nØr3mors3) y ella (@v3tyalda_bea). Pinchan juntos (b2b). Géneros: techno, hard groove y progressive house. No usar "techno industrial".

## Tono e idioma (decidido por Contenido, 6 nov 2026; Rubén delegó)
- Tono: oscuro y elegante en la estética, cercano en el texto. Protagonista: la química del dúo en cabina (dos personas, un solo groove). Nada de clichés "underground/rave" vacíos.
- Idioma: español primero, una línea corta en inglés para alcance internacional. Gancho en pantalla en inglés (corto, universal).
- Momentos: Contenido elige del vídeo los drops, transiciones entre los dos y planos con complicidad o público.

## Agentes
| Agente | Cuándo | Qué hace | Skills |
|---|---|---|---|
| Estratega IG | domingo | Lee métricas, decide el plan de la semana y el objetivo (guardados y compartidos) | ig-content-planner, ig-profile-optimizer |
| Contenido | lunes | Elige momentos e ideas, escribe captions y hashtags, 1 carrusel a la semana; pasa el guion a Edición | ig-caption-writer, ig-hashtag-strategist, ig-humanizer, ig-carousel-planner, remotion (remotion-markup, remotion-captions) |
| Publicación | diario (hora por fijar) | Publica solo lo aprobado del plan (b1nary/plan-publicacion.json) | vidIQ |
| Referentes | domingo | Selecciona los reels con más rendimiento del nicho (dúos DJ, techno/progressive) y los desglosa: gancho, tipografía, ritmo, duración | vidIQ outliers + watch, ig-hook-extractor |
| Estilo | domingo, tras Referentes | Convierte los referentes en la guía de estilo (b1nary/estilo.md) y busca skills/plugins de edición útiles | SearchSkills/SearchPlugins |
| Edición | lunes | Monta los vídeos siguiendo estilo.md (script b1nary/edicion/render3.py); para animaciones o textos que ffmpeg+Pillow no resuelven bien, usa Remotion | ffmpeg, Pillow, remotion (remotion-best-practices) |
| Auditoría | tras cada montaje | Revisa cada vídeo contra el checklist de estilo.md; si algo falla, vuelve a Edición. Repite hasta que todo pasa | revisión de fotogramas, BPM y loudness |
| Comunidad | miércoles | Analiza el nicho, extrae ganchos, propone colaboraciones | ig-audience-insights, ig-hook-extractor |

## Reglas de partida (aprendidas con nØr3mors3, aplicables a cuenta nueva)
- Reels de 15 s, arrancan en el golpe, frase gancho en pantalla desde el primer fotograma.
- 3-5 hashtags por tamaño (nicho / medio / amplio).
- Publicar con regularidad, sin huecos de semanas.
- Las Collabs con clubs/colectivos multiplican el alcance.

## Publicación (desde 6 nov)
Vídeos alojados en el repo noremorse-web (media/b1/), solo como hosting. Tareas programadas de un solo uso a las 20:30 Madrid, lun 9 a sáb 14 nov, que publican la entrada del día de plan-publicacion.json.

## Cuenta
vidIQ: @b1nary.muzik.es conectada (platformAccountId 29027722416848736). Publicación usa SIEMPRE este id, nunca el de nØr3mors3.

## Aprobaciones
Igual que el sistema de nØr3mors3 (tarjeta + correo, vale la primera respuesta), con registro propio en b1nary/sistema/decisiones.json y asunto "[b1nary · DECISIÓN B-n]", enviado desde <EMAIL_BOOKING> a <EMAIL_PERSONAL_RUBEN>. Nada se publica sin OK de Rubén.

## Pendiente de Rubén
- Material fuente: el vídeo largo (2026-09-13 02-28-24.mov, 1,5 GB) no se puede bajar desde aquí (límite 10 MB en Drive; red bloqueada). Opción recomendada: subirlo a YouTube como "oculto" y pasar el enlace.


| Consejeros | cada día 06:27 | Deciden la hora de publicación del día con el análisis del nicho de los 10 días anteriores (b1nary/consejeros/) | vidIQ |
| Analistas de stories + Contenido de stories + Auditoría | cada día | Ver b1nary/stories.md. Publicación de stories manual | vidIQ, Pillow |

## Flujo de vídeo (desde 6 nov, petición de Rubén)
Referentes → Estilo (estilo.md) → Contenido (idea y texto) → Edición → Auditoría (en bucle hasta que pasa) → aprobación de Rubén → Publicación.

## Regla permanente: colaboradores (Rubén, 2026-11-06, sustituye a las etiquetas)
Los reels se marcan como COLABORACIÓN con @n0r3mors3 y @v3tyalda_bea (invitación que ellos aceptan a mano). Ni Windsor ni vidIQ permiten invitar colaboradores al publicar: tras cada reel, avisar a Rubén para que lo haga en la app (Editar > Etiquetar personas > Invitar colaborador). Sin menciones en el caption. Stories: rótulo amarillo con ambas cuentas grabado (no hay colaboración en stories).

## Skill de Remotion (Rubén, 2026-11-09)
Contenido y Edición disponen del plugin `remotion`: empezar por remotion-best-practices (router); remotion-create (proyecto nuevo), remotion-markup (animación y efectos), remotion-captions (subtítulos animados), remotion-render (exportar), remotion-studio (previsualizar). Regla: el estilo sigue siendo el de estilo.md (glitch, letras amarillas, logo final, loudnorm -12 LUFS, 1080x1920); Remotion es una herramienta, no cambia la identidad. Auditoría revisa igual cada vídeo. Los reels ya aprobados siguen con render3.py; Remotion se estrena en los próximos.
