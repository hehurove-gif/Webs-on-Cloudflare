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

## Esqueletos de carga
La plantilla ya los trae (`public/js/esqueletos.js` y el final de `styles.css`): marca cada bloque con `data-skel`. En un proyecto existente, copia esas dos piezas.

- Solo con JavaScript: sin él, el contenido se ve.
- Tope de tiempo, para que nunca se queden pegados.
- `aria-busy` mientras cargan y sin movimiento con `prefers-reduced-motion`.
- La capa ocupa el sitio del bloque, así que quitarla no mueve la página.

Para datos que llegan por `fetch`, usa un hueco del mismo tamaño que el resultado y quítalo tanto si llega como si falla (con mensaje de error). En una página estática ligera el esqueleto retrasa lo que se ve: mide y, si estorba, déjalo solo en las zonas con datos.

## Comprobar
Capturas con Playwright a 390 y 1440 px, en claro y oscuro si hay temas, y míralas antes de dar la fase por buena.
