# Manual de montaje de reels y stories con Remotion (Cabina Roja, v2)

Hecho el 9 nov 2026 en el Mac de Rubén. Complementa `redes/v2/estilo.md` (sección Montaje) con el **cómo**: scripts, parámetros y lecciones. Los vídeos NO están en el repo (ver `.gitignore`); se leen de la carpeta "videos to " del Drive sincronizado (ruta en `CLAUDE.md`).

## Qué hay aquí
| Archivo | Para qué |
|---|---|
| `src/Reel.tsx` | La composición: REC, losas rojas, ganchos, cuenta atrás, créditos y transiciones (TransitionSeries). |
| `src/Root.tsx` | Registra Reel1, Reel2, Reel3 y Story1-3 con la duración de `manifest3.json`. |
| `src/manifest3.json` | Salida de `plan4.py`: fragmentos, duraciones en fotogramas, transiciones y marcas (golpe, losa, créditos). |
| `src/manifest.json` | Fragmentos de las stories (v1); `plan4.py` lo lee para **no repetir planos** entre stories y reels. |
| `prep.py` | Detecta BPM y fase del pulso de cada clip (numpy + ffmpeg) y localiza la carpeta de vídeos. |
| `bpm.json` | BPM/fase ya calculados de los clips de Specka del 7 nov. |
| `plan4.py` | Elige fragmentos sin repetir, los corta al compás con ffmpeg y genera `manifest3.json` y los audios continuos. |
| `renderv2.py` | Renderiza los 6 vídeos y los recomprime a < 6,3 MB. |
| `TRANSICIONES_v2.md` | Catálogo de transiciones y equivalentes en CapCut/Premiere para el equipo de contenido. |

## Puesta en marcha
```bash
cd redes/v2/edicion/remotion-reels
brew install ffmpeg            # y Node 20+; Python 3 con numpy
npm ci                         # si npm falla con EACCES en ~/.npm: npm_config_cache=/tmp/npmcache npm ci
export VIDEOS_DIR="<carpeta 'videos to '>"   # opcional; por defecto busca el Drive sincronizado
python3 plan4.py               # corta fragmentos a public/ (tarda; Drive lee bajo demanda)
python3 renderv2.py            # 6 renders a 720x1280 + recompresión; salida en out2/
```
Copiar los resultados a la carpeta `montajes` del Drive de nor3mors3es. **Nunca** borrar los originales ni los montajes anteriores; los nuevos llevan sufijo `_v2`, `_v3`...

## Lecciones técnicas (importantes)
- **Remotion 4.0.330 fijado**: las versiones nuevas (4.0.5xx) exigen macOS 15 en el compositor; este Mac tiene macOS 13. No actualizar sin comprobarlo. En `remotion.config.ts` no usar `Config.setRspack` (no existe en 4.0.330).
- **ffmpeg de Homebrew no trae `drawtext`**: los textos se hacen en Remotion (React + Anton), no con ffmpeg.
- **Los clips son HEVC 1080x1920**: `plan4.py` los transcodifica a H.264 con GOP corto (`-g 15`) para que Remotion pueda buscar fotogramas. La lectura desde Drive a veces falla ("Stale NFS file handle", "Invalid NAL"): `extract()` reintenta hasta 3 veces y valida la duración.
- Render a 720x1280 con `--scale 0.6667`. Un render largo (1474 fotogramas) puede colgarse; relanzar con `--concurrency 2`.
- **Tamaño**: Rubén necesita < 6,3 MB por archivo para bajarlos desde la nube. `renderv2.py` calcula la tasa de vídeo = 6,05 MB·8 / duración − 96 kbps de audio (tope 3,8 Mbps). Con 49 s sale ~0,9 Mbps a 720p: aceptable; a 1:30 se vería mal.

## Reglas de montaje aplicadas (resumen de `estilo.md`)
1. Planos de 1,7-2,8 s: 4 o 6 pulsos al BPM del clip (`plan4.py`), nunca 0,9 s.
2. **Todos los cortes caen en el pulso.** La rejilla de pulsos se calcula con `prep.py` (BPM + fase). La transición dura ≤ 0,23 s y *empieza* en el pulso: cada plano se extiende `d` fotogramas de cola para solaparse con el siguiente (TransitionSeries).
3. **Una transición cada 3 cortes** (los demás, en seco), rotando: whip pan con desenfoque → destello blanco → zoom punch → caída a negro → destello rojo #E50914. El **golpe** (drop) siempre lleva zoom punch.
4. **Audio continuo en "Espera al golpe" y "Pongo este tema"**: el primer fragmento fija el audio de todo el reel (`base_audio()`); los demás planos van mudos. El golpe se localiza midiendo la energía RMS (ventana 0,5 s) y se alinea con un pulso: IMG_2989 → golpe a 21,1 s; IMG_2983 → 32,5 s. Texto y cuenta atrás se colocan por número de pulso (`marks` del manifest).
5. **La duración del reel la limita el clip del primer fragmento** (el más largo mide ~50 s): por eso "Pongo este tema" dura ~49 s y no 60-90 s. Para más habría que encadenar dos tomas (rompe el audio continuo).
6. Texto legible: hueso con borde negro y sombra; nunca en rojo sobre luz roja. Créditos finales en líneas separadas con interlineado 1,15 y 22 px de separación. Sin etiqueta "CABINA ROJA" visible (es el nombre interno del estilo).
7. S[●]LO con punto rojo (círculo CSS; sobre losa roja el punto va en hueso para que se vea). Pie del reel 1: `@solotheclub @speckaclub @operation_electro`.
8. Loop: el reel 1 empieza y acaba con la misma losa; en 2 y 3 los últimos 9 fotogramas funden al primer fotograma.

## Identificación de personas en los clips (de `CLAUDE.md`)
DJ con gorra y camiseta SOLO = **Rubén (nØr3mors3)**; FUNKA04 = el rubio; NUTEL = el calvo; KRAWL & TRØIDA = los dos (IMG_3020 es de ellos). Ojo: en las stories v2 el título "SOLO THE CLUB" sobre los planos de Rubén conviene cambiarlo por nØr3mors3 + mención al colectivo; pendiente de confirmar con Rubén.

## Pendiente / mejoras
- Leer `estilo.md` desde el repo (ya no hace falta `/mnt/project-files`).
- Validar la rejilla de pulsos de clips con BPM en el borde del rango de búsqueda (118-152): IMG_3021 y IMG_2994.
- Auditar referentes de nicho con vidIQ para confirmar el catálogo de transiciones (el catálogo actual sale de `estilo.md` y de los referentes allí listados).
