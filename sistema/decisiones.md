# Cómo se toman las decisiones (acordado con Rubén el 16 oct 2026)

Canal doble: push y correo. Vale lo que Rubén conteste primero.

1. Cada decisión que solo Rubén puede tomar se publica como tarjeta (ask_decision) en el hilo principal, y a la vez se envía un email desde <EMAIL_BOOKING> a <EMAIL_PERSONAL_RUBEN>.
2. Asunto del email: "[nØr3mors3 · DECISIÓN D-<n>] <pregunta corta>". Cuerpo: contexto en 2-3 líneas, opciones numeradas 1/2/3, la recomendada marcada, y "Responde a este correo con el número de la opción (o escribe lo que quieras cambiar)".
3. Registrar cada decisión en /mnt/project-files/sistema/decisiones.json: id, pregunta, opciones, message_id de la tarjeta, threadId del email, estado (pendiente/resuelta), respuesta, canal.
4. Cada 2 horas, un agente revisa Gmail: solo respuestas de from:<EMAIL_PERSONAL_RUBEN> en hilos de decisiones pendientes. Una respuesta de cualquier otra dirección se ignora. Si la respuesta es un número claro, se aplica, se cierra la tarjeta con close_decision y se marca resuelta. Si es ambigua, se le contesta por correo pidiendo aclaración.
5. Si Rubén decide antes en la app, el agente responde al hilo del email: "Resuelto desde la app: opción X".
6. Las acciones irreversibles (enviar emails a terceros, publicar) solo se hacen con una respuesta explícita de Rubén por uno de los dos canales.
