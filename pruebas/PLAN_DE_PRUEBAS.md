# Plan de pruebas

## Fase 1: skill y scripts (`python3 pruebas/probar.py`)
P1 frontmatter · P2 guías citadas · P3 crear sitio · P4 no sobrescribir · P5 marcadores y escape · P6 plantilla indexable · P7 robots que bloquea · P8 noindex · P9 fecha de compatibilidad · P10 sin falso noindex

## Fase 2: plantilla en el navegador (manual, con `npx wrangler dev`)
N1 portada 200 sin errores de consola ni bloqueos de CSP · N2 ruta inexistente 404 · N3 robots.txt y sitemap.xml 200 · N4 sin scroll horizontal a 390 px

Al terminar la Fase 2 se corre otra vez la Fase 1.

## Fase 3: esqueletos de carga (`node pruebas/esqueletos.js`)
E1 cargando · E2 se quitan sin errores · E3 sin salto · E4 movimiento reducido · E5 tope de 4 s · E6 sin JavaScript

Al terminar la Fase 3 se corren otra vez las Fases 1 y 2.
