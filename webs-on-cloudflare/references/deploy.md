# Fase 6: deploy en Cloudflare

Documentación vigente: https://developers.cloudflare.com/workers/static-assets/ . Si un comando o menú no coincide, consulta la documentación antes de insistir.

## Configuración
`wrangler.jsonc` de un sitio estático (sin `main` ni `binding`, que solo aplican si hay código de Worker):

```jsonc
{
  "name": "mi-sitio",
  "compatibility_date": "AAAA-MM-DD",
  "assets": { "directory": "./public", "not_found_handling": "404-page" }
}
```

Si `wrangler dev` dice que la fecha de compatibilidad es más nueva que la que soporta, actualiza wrangler o usa la fecha que indica el error.

Una SPA usa `"not_found_handling": "single-page-application"`. Para API, agrega `main` y `"run_worker_first": ["/api/*"]`.

## Publicar
- Manual: `npx wrangler deploy` (requiere `npx wrangler login` de la persona).
- Automático (recomendado): en el panel, conectar el repo de GitHub con Workers Builds; comando de deploy `npx wrangler deploy`. Desde ahí, cada push a la rama de producción publica, así que corre las pruebas antes del push.

## Si usa D1
Publicar no aplica las migraciones. Corre `npx wrangler d1 migrations apply NOMBRE --remote` antes del push que las necesita, con el visto bueno de la persona, y haz cambios compatibles con el código que sigue en línea (agregar antes de quitar).

## Dominio
El dominio debe ser una zona en la misma cuenta de Cloudflare que el Worker. En el Worker: Settings, Domains & Routes, Custom Domain. O en `wrangler.jsonc`: `"routes": [{ "pattern": "ejemplo.com", "custom_domain": true }]`.

Varios sitios en un dominio (`ejemplo.com/blog`): un Worker por sitio con su ruta, o un Worker principal que reenvía con Service Binding. En una subcarpeta usa rutas de recursos relativas y redirige `/blog` a `/blog/`.

## Después de publicar
Pide o comprueba: la portada carga, una ruta inexistente da 404, `/robots.txt` y `/sitemap.xml` abren. Con el dominio ya activo, considera `"workers_dev": false` para no tener el sitio duplicado en `*.workers.dev`.

Si tienes un MCP de Cloudflare, revisa primero qué permite: el de Developer Platform está en desuso y no administra DNS; el de la API (https://mcp.cloudflare.com/mcp) cubre toda la API. Confirma con la persona antes de cambiar DNS o borrar recursos, y verifica en qué cuenta estás si hay varias.
