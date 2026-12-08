# Fase 4: primer MVP

- Por defecto: HTML, CSS y JS sin build, servidos por Workers Static Assets. Usa un generador (Astro, Eleventy) solo si hay muchas páginas o contenido que se repite. Tailwind o Bootstrap si la persona los prefiere.
- Parte de la plantilla (`scripts/nuevo_sitio.py`) o del repo existente.
- Orden: contenido real y estructura semántica, luego enlaces y formulario, después estilo básico. La animación es de la fase 5.
- Un formulario que no envía a ningún lado no es un MVP: conéctalo a un Worker o a un servicio, o cámbialo por un enlace de correo o WhatsApp.
- Secretos fuera del repo: `npx wrangler secret put NOMBRE`; en local `.dev.vars` (ignorado por git).
- Probar en local: `npx wrangler dev`.

## Plan de pruebas mínimo
La página carga sin errores de consola; cada enlace interno tiene destino; la acción principal funciona; a 390 px no hay scroll horizontal; una ruta inexistente da 404.
