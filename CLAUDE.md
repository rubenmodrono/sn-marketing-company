# CLAUDE.md · Contexto del proyecto "Marketing y Visibilidad DJ"

Este repo es una copia de lectura de las guías, scripts y planes del proyecto, para que una sesión de Claude Code local (Mac de Rubén, sin acceso a la carpeta del proyecto en la nube) entienda todo el desarrollo. Escribe y responde siempre en español. Rubén es el DJ y quien aprueba todo.

## Qué es
Rubén gestiona su carrera como DJ con un "equipo de agencia de marketing" formado solo por agentes de Claude (sin equipo humano y sin presupuesto). Objetivo: más alcance, más bookings en clubs y festivales, y crecer en redes.

Hay **dos equipos independientes que NO se mezclan** (carpetas, marcas, hashtags, textos y calendarios separados):

| Equipo | Carpeta | Qué es |
|---|---|---|
| nØr3mors3 | `redes/`, `redes/v2/`, `booking/`, `lanzamientos/`, `sistema/` | El DJ en solitario |
| b1nary | `b1nary/` | Dúo b2b de Rubén (@n0r3mors3) y su pareja (@v3tyalda_bea), cuenta @b1nary.muzik.es |

## Reglas que no se rompen
1. **Nada se publica ni se envía sin OK de Rubén** (reels, stories, emails a terceros). Ver `sistema/decisiones.md`.
2. **Nunca "techno industrial"**: no va con su estilo. Evitar el término en bios, captions y emails.
3. **S[🔴]LO** se escribe siempre con punto rojo (S[🔴]LO The Club) en vídeos y textos del colectivo.
4. **La Real (Asturias) y Birmingham son INFLUENCIAS**: Rubén no trabajó ni pinchó en La Real; no insinuarlo. Sí pinchó en otros clubs de Asturias.
5. Booking solo en **Madrid** por ahora (no Oviedo).
6. Estilo visual de nØr3mors3 = **Cabina Roja** (tipografía Anton animada, negro/blanco hueso/rojo, REC parpadeante, grano y viñeta). b1nary = glitch con letras amarillas y logo final. No mezclar identidades.
7. **Todos los reels y stories de nØr3mors3 = cortes rápidos al compás con transiciones**, nunca el vídeo entero. Cortes de 1,5-3 s; duración variable (hasta 1:30). Detalle en `redes/v2/estilo.md`.
8. Los reels de b1nary llevan a @n0r3mors3 y @v3tyalda_bea como colaboradores (no menciones en caption); Rubén invita a mano.
9. Los clips repetidos decaen: si no hay material nuevo, no se repite clip ni frase; se pide material a Rubén.
10. No subir al repo vídeos, WAV ni secretos (ver `.gitignore`). Los emails y datos personales están sustituidos por marcadores `<EMAIL_...>` porque el repo es público.

## El DJ (nØr3mors3)
- Madrid. Techno, hard groove y progressive house. Asturiano; La Real y Birmingham como influencias.
- Punto de partida (16 oct 2026): Instagram ~516 seguidores, TikTok ~5.800, sets en Mixcloud, temas propios en Spotify, RA con 35 fechas pasadas.
- Lanzamientos independientes (LANDR, Spotify desde 16 oct 2026): **INFLUENCES** (techno, inspirado en Joey Beltram y The Advent) y **yAgo** (aire Tresor, dedicado a su mejor amigo del colegio que falleció muy joven: tratar con mucha sensibilidad).
- Colabora con el colectivo S[🔴]LO The Club (Specka, Madrid) y entrará a formar parte. Fecha 7 nov 2026 en Specka: S[🔴]LO x OPERATION con FUNKA04, NUTEL, KRAWL & TRØIDA y nØr3mors3.
- Instagram de artistas/sala: @funka_04 · @nutel._ · @krawl_troida · @speckaclub · @solotheclub · @operation_electro. En los vídeos de Specka: Rubén = DJ de gorra y camiseta SOLO; FUNKA04 = el rubio; NUTEL = el calvo; KRAWL & TRØIDA = los dos.
- Enlaces: TikTok tiktok.com/@n0r3mors3 · RA ra.co/dj/nor3mors3 · Mixcloud mixcloud.com/n0r3mors3 · Spotify open.spotify.com/artist/33xK9QpzWujPgHtgsVGkIV · Press kit https://rubenmodrono.github.io/noremorse-web/ (repo `noremorse-web`).
- Email de booking y email personal de Rubén: no están en el repo (pídeselos o mira Gmail conectado).

## Cómo trabaja el equipo (resumen)
- **Redes nØr3mors3** (`redes/equipo-redes.md`, método v2 en `redes/v2/equipo.md`): Estratega IG (domingo, métricas y plan en `redes/plan-semana.md`), Referentes y Estilo (domingo), Contenido (lunes), Edición y Auditoría (lunes, bucle hasta pasar el checklist de `estilo.md`), Publicación (diario 12:52, solo lo aprobado), Consejeros (hora óptima según el nicho), Comunidad (miércoles; ganchos y colaboraciones), Stories (`redes/v2/stories.md`).
- **b1nary**: `b1nary/equipo.md`, `b1nary/estilo.md`, `b1nary/stories.md`, `b1nary/plan-publicacion.json`. Publica vía Windsor.ai (la cuenta puede estar desconectada).
- **Booking**: `booking/` y lotes de emails a salas de Madrid; Rubén aprueba cada lote (martes/jueves).
- **Decisiones**: tarjeta push + correo con opciones numeradas; vale la primera respuesta (`sistema/decisiones.md`).
- **vidIQ**: publica reels de Instagram y da métricas. Cada equipo usa su propia cuenta/correo de vidIQ. Un token caducado solo se arregla reconectando en claude.ai.

## Edición de vídeo (scripts)
- nØr3mors3: `redes/v2/edicion/` (`cortes.py`, `fotos.py`, `render_v2.py`, `render_v3.py`, y `remotion/` con la tipografía Anton animada). Fuente: `redes/v2/fuentes/Anton-Regular.ttf`.
- b1nary: `b1nary/edicion/` (`render2.py`, `render3.py`, `stories_pack.py`, `*.json` de especificación) y fuentes en `b1nary/branding/fuentes/`.
- Requiere ffmpeg (y Node para Remotion). Los vídeos de origen NO están en el repo.

## Rutas y material (en el Mac)
- Vídeos de Specka y nuevos: Drive de nor3mors3es, carpeta "videos to ":
  `/Users/ruben/Library/CloudStorage/GoogleDrive-nor3mors3es@gmail.com/Mi unidad/videos to`
- Carpeta de trabajo local ya aprobada: `/Users/ruben/Documents/rmx-buildups`.
- Los vídeos grandes (138-277 MB) se comprimen en el Mac con ffmpeg; **no borrar los originales**.
- Los vídeos de salida, WAV (INFLUENCES, yAgo) y logos/imágenes viven en la carpeta compartida del proyecto en la nube y en Drive, no aquí.

## Mapa del repo
- `redes/` planes semanales (`plan-semana.md`, `semana-*`), ganchos, colaboraciones, ideas de vídeos nuevos (`2026-11-09-drive/`).
- `redes/v2/` método v2 de nØr3mors3: `estilo.md`, `equipo.md`, `stories.md`, `consejeros/`, `edicion/`, `stories/` (planes diarios).
- `b1nary/` equipo independiente (estilo, equipo, stories, consejeros, edición, planes de stories).
- `lanzamientos/` textos y plan de reels de INFLUENCES y yAgo.
- `booking/` lotes de contacto con salas/colectivos.
- `sistema/` reglas de decisiones.

Para el estado más reciente lee primero `redes/plan-semana.md`, `redes/v2/estilo.md` y `redes/v2/equipo.md`.
