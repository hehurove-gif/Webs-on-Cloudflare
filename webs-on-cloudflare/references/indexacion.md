# Fase 7: que Google encuentre el sitio

## En el código (lo haces tú)
Corre `python3 scripts/revisar_indexacion.py public --dominio ejemplo.com`.
- `title` y `meta description` propios por página, un `h1`, `lang`, `canonical` absoluto, sin `noindex`.
- `robots.txt` en la **raíz** del dominio; Google ignora los de subcarpetas. Debe listar cada sitemap, también los de subsitios.
- `sitemap.xml` con URLs absolutas y canónicas.
- Páginas privadas (admin, cuenta) con `noindex`.
- Cloudflare puede anteponer reglas contra bots de IA al `robots.txt` (managed robots.txt). No bloquea a Googlebot, pero revisa el archivo publicado, no solo el del repo.

## Search Console (lo hace la persona)
1. Elegir **primero** la cuenta de Google que será dueña.
2. https://search.google.com/search-console , Agregar propiedad, **Dominio**, `ejemplo.com`.
3. Copiar el TXT `google-site-verification=...` y crearlo en Cloudflare: DNS, Add record, TXT, nombre `@`.
4. Verificar. Dejar el registro puesto.
5. Sitemaps: enviar cada uno. Inspección de URLs: Solicitar indexación de las páginas principales.

Cuenta equivocada: en la cuenta original, Configuración, Usuarios y permisos, añadir la correcta como Propietario. Para independizarla, que la nueva verifique con su propio TXT antes de quitar el anterior.

La indexación puede tardar de días a semanas. `site:ejemplo.com` vacío no explica la causa; la Inspección de URLs sí.

## Google Analytics (opcional)
1. La persona crea la propiedad en https://analytics.google.com y un flujo web; pasa el ID `G-XXXXXXXXXX`.
2. Pégalo en `public/js/analytics.js` de la plantilla.
3. Si hay Content-Security-Policy, debe permitir googletagmanager.com y google-analytics.com (la plantilla ya lo hace).
4. Actualiza cualquier texto que diga que no hay cookies, y agrega aviso de privacidad y de cookies según la ley que aplique.
5. Comprobar en Informes, Tiempo real.

Si ya existe Google Tag Manager, no agregues un segundo script: la etiqueta va dentro del contenedor.

## Google Business Profile
Solo si el negocio atiende clientes en persona. Marcas, organizaciones y negocios solo en línea no califican: https://support.google.com/business/answer/13763036 . La verificación la hace la persona en https://business.google.com .

## MCP y herramientas
Antes de prometer automatización, lista las acciones disponibles. Un conector de reportes (por ejemplo Windsor.ai) puede leer Search Console sin poder crear propiedades, enviar sitemaps ni pedir indexación.

## Seguimiento
Una o dos semanas después: páginas indexadas, errores en Páginas, impresiones y consultas. Ajusta títulos y contenido con esos datos.
