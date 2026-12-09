---
name: webs-on-cloudflare
description: Lleva un sitio web desde la idea hasta aparecer en Google, en fases - tema, investigación, alcance, MVP, diseño y animación, deploy en Cloudflare e indexación. Úsala al crear, publicar o indexar una web o landing.
---

# Webs en Cloudflare: de la idea a Google

Guía a la persona por siete fases. Cada una termina con un entregable y una puerta: algo que se comprueba antes de seguir. El objetivo es que un sitio no se quede a medias ni publicado sin que nadie lo encuentre.

## Antes de empezar

- Mira qué ya existe: repo, dominio, dev server, documentos de marca, fases hechas. Entra en la fase que corresponda; no repitas las anteriores si ya están resueltas.
- Habla en el idioma de la persona.
- Anota las decisiones en `docs/BRIEF.md` del proyecto, para que otra sesión pueda retomar sin preguntar de nuevo.
- Crear cuentas, comprar dominios, pagar y verificar identidad los hace la persona. Dale los pasos exactos y espera el dato que te falte.

## Reglas de trabajo en todas las fases

- **Reutiliza antes de escribir:** función existente, API de la plataforma, framework o repo público con licencia compatible.
- **Commits pequeños:** al cambiar 2 o más archivos, haz commit; si la sesión se corta hay de dónde partir. Respeta la política de ramas del repo; si la persona pide trabajar en `main`, hazlo ahí.
- **Pruebas acumuladas:** al cerrar cada fase con código, escribe su plan en `docs/PLAN_DE_PRUEBAS.md`, corre primero los planes anteriores sin reescribirlos y luego el nuevo. Corrige antes de avanzar.
- **No inventes resultados:** si algo no se pudo probar (producción, un panel, un correo), dilo.

## Fases

| # | Fase | Entregable | Puerta para avanzar | Guía |
|---|------|-----------|---------------------|------|
| 1 | Idea / tema | Una frase: para quién, qué problema, qué acción debe hacer | La persona la aprueba | `references/descubrimiento.md` |
| 2 | Investigar | Competidores, palabras que la gente busca, referencias visuales, con enlaces | Hay datos con fuente, no suposiciones | `references/descubrimiento.md` |
| 3 | Delimitar | `docs/BRIEF.md` con lo que entra y lo que NO entra | La persona aprueba el alcance | `references/descubrimiento.md` |
| 4 | MVP | Sitio mínimo funcionando en local | Plan de pruebas 4 en verde | `references/mvp.md` |
| 5 | Front: diseño y animación | Identidad, estados, esqueletos de carga, movimiento, móvil | Pruebas 4 y 5 en verde, capturas revisadas | `references/frontend.md` |
| 6 | Deploy en Cloudflare | URL pública con dominio y despliegue por push | La URL responde (confirmado por ti o la persona) | `references/deploy.md` |
| 7 | Indexación | Search Console, sitemap enviado, analítica | Sitemap leído y URL solicitada | `references/indexacion.md` |

Lee la guía de una fase justo antes de empezarla, no todas al inicio.

Las fases 1 y 3 necesitan la aprobación de la persona porque cambiar de tema después obliga a rehacer todo. Entre las demás, avanza e informa en pocas líneas.

## Atajos

- Proyecto nuevo: `python3 scripts/nuevo_sitio.py DESTINO --nombre "..." --dominio ejemplo.com --descripcion "..."` copia la plantilla (HTML + CSS puro, esqueletos de carga, 404, robots, sitemap, cabeceras, wrangler).
- Antes de publicar y en la fase 7: `python3 scripts/revisar_indexacion.py DESTINO/public --dominio ejemplo.com`.
- Solo piden indexar un sitio existente: ve a la fase 7.

Las rutas `scripts/`, `assets/` y `references/` son relativas a la carpeta de esta skill.
