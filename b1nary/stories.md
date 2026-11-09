# Flujo de stories de b1nary (propuesto 6 nov 2026)
Mismo patrón que los reels: Analistas → Contenido → Auditoría → publicación.

| Departamento | Cuándo | Qué hace |
|---|---|---|
| Analistas de stories | cada día, antes de Contenido | Estudian qué stories dan impacto en el nicho (formato, ritmo, stickers, cuántas al día, a qué hora) y fijan el brief del día |
| Contenido de stories | cada día | Hace de 4 a 6 stories 1080×1920 con el estilo glitch de b1nary (imágenes y clips cortos de b1nary/clips y del set), con el texto y el sticker sugerido en cada una |
| Auditoría | tras Contenido, en bucle | Revisa cada story contra el checklist (gancho, legibilidad, zona segura, estilo, género correcto) y devuelve a Contenido lo que falle |
| Publicación | cada día | MANUAL (ver límite) |

## Límite importante
La conexión con Instagram que tenemos (vidIQ) solo publica Reels. No puede publicar stories, ni leer las stories de otras cuentas (son privadas y desaparecen). Por eso:
- Los analistas se basan en señales que sí podemos medir (reels y TikTok del nicho, métricas propias de b1nary) y en buenas prácticas de stories.
- La publicación de stories la hacéis vosotros: cada mañana tenéis el pack en b1nary/stories/AAAA-MM-DD/ con las imágenes numeradas, el orden y la hora sugerida. Se pueden programar desde Meta Business Suite o subir a mano.
Si queréis que se publiquen solas, habría que conectar una herramienta que sí soporte stories.

## Promoción del set completo (pedido por Rubén, 6 nov)
Set B1NARY-002 en Mixcloud: https://www.mixcloud.com/b1narymuzikes/b11nary-002/ (3 h 01 min; tags progressive house, melodic house, melodic trance, melodic techno). Regla: cada día, al menos 1 story promociona el set con el sticker de enlace. Primer pack: stories/2026-11-06-set-mixcloud/.

## Publicación automática de stories (pendiente)
Rubén quiere que las stories se suban solas. vidIQ no puede. Se ha ofrecido conectar Windsor.ai for Social Media o Supermetrics; hay que comprobar con el conector conectado que de verdad publica stories (no está confirmado) antes de darlo por resuelto.

## Publicación automática de stories (ACTIVA desde 2026-11-06)
Conector Windsor.ai for Social Media conectado. Hay conector que publica stories: `execute_action` connector `instagram`, action `create_story`, account `17841440718430329`, params `{"image_url": "<URL pública JPEG>"}` o `{"video_url": ...}` (MP4/MOV ≤100 MB, 3-60 s). Publica AL MOMENTO (sin programar) y NO admite stickers ni caption: el enlace al set de Mixcloud no es clicable por esta vía (el sticker se añade a mano). Imágenes alojadas en raw.githubusercontent.com/rubenmodrono/noremorse-web/main/media/b1/stories/. Primera prueba: story-set-01 publicada 2026-11-06 (media id 18424696594157254).

### Música en las stories (Rubén, 2026-11-06)
Las stories salen como VÍDEO de 14 s: la imagen glitch con zoom lento + audio del set (loudnorm -12 LUFS), no como JPG. Se generan con ffmpeg desde el vídeo original (momentos de los reels: 1832.85, 2552.9, 3526.5, 4161.4, 9599.3, 6835.35 s). Vídeos en stories/videos/ y alojados en media/b1/stories/*.mp4 del repo noremorse-web; publicar con create_story video_url.
