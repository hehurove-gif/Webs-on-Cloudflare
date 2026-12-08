# Fase 5: diseño y animación

Si la sesión tiene skills de diseño o movimiento (por ejemplo `frontend-design`, `animate`, `review-animations`), cárgalas y síguelas; lo de abajo es el piso.

## Diseño
- Usa la marca si existe. Si no, define pocos tokens en `:root`: 1 color de acento, neutros, 2 tipografías, escala de espacios.
- Evita el aspecto genérico: jerarquía clara, textos concretos, fotos o producto reales.
- Móvil primero; áreas táctiles de al menos 24 px; contraste de texto 4.5:1; foco visible.
- Imágenes WebP o AVIF con `width` y `height` para que la página no salte.

## Animación
- Cada movimiento tiene un motivo (orientar, dar respuesta, mostrar relación). Si no, quítalo.
- CSS primero. Anima `transform` y `opacity`. Interfaz: 150 a 300 ms.
- Respeta `prefers-reduced-motion`.
- El contenido debe verse sin JavaScript y en navegadores sin la función: nunca dejes `opacity: 0` esperando a un script.

## Comprobar
Capturas con Playwright a 390 y 1440 px, en claro y oscuro si hay temas, y míralas antes de dar la fase por buena.
