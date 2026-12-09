// Fase 3: esqueletos de carga. Con el sitio de la plantilla en `npx wrangler dev --port 8796`:
//   NODE_PATH=$(npm root -g) node pruebas/esqueletos.js
const { chromium } = require('playwright');
const B = process.env.BASE_URL || 'http://localhost:8796/';
let fallas = 0;
const t = (n, ok) => { console.log((ok ? 'PASA  ' : 'FALLA ') + n); if (!ok) fallas++; };
const estado = (p) => p.evaluate(() => ({
  on: document.documentElement.classList.contains('skel-on'),
  busy: document.querySelector('main').getAttribute('aria-busy'),
  capa: getComputedStyle(document.querySelector('[data-skel]'), '::after').content,
  anim: getComputedStyle(document.querySelector('[data-skel]'), '::after').animationName,
  alto: document.querySelector('[data-skel]').offsetHeight,
}));

(async () => {
  const b = await chromium.launch();
  const abrir = async (opciones, retener) => {
    const p = await (await b.newContext(opciones)).newPage();
    const errores = [];
    p.on('pageerror', (e) => errores.push(e.message));
    // Retiene la hoja de analytics para observar la página antes del evento load.
    let soltar = () => {};
    if (retener) {
      const espera = new Promise((r) => { soltar = r; });
      await p.route('**/analytics.js', async (ruta) => { await espera; await ruta.continue(); });
    }
    await p.goto(B, { waitUntil: retener ? 'commit' : 'load' });
    if (retener) await p.waitForFunction(() => document.querySelector('main [data-skel]:last-child') && getComputedStyle(document.querySelector('[data-skel]')).position === 'relative');
    return { p, soltar, errores };
  };

  let x = await abrir({}, true);
  const cargando = await estado(x.p);
  t('E1 cargando: capa, brillo y aria-busy', cargando.on && cargando.capa === '""' && cargando.anim === 'brillo');
  x.soltar();
  await x.p.waitForFunction(() => !document.documentElement.classList.contains('skel-on'));
  const fin = await estado(x.p);
  t('E2 al cargar se quitan, sin errores', fin.capa === 'none' && fin.busy === null && x.errores.length === 0);
  t('E3 quitarlos no cambia la altura', fin.alto === cargando.alto);

  x = await abrir({ reducedMotion: 'reduce' }, true);
  t('E4 sin animación con movimiento reducido', (await estado(x.p)).anim === 'none');
  await x.p.waitForTimeout(4300);
  t('E5 tope de 4 s aunque la carga no termine', !(await estado(x.p)).on);
  x.soltar();

  x = await abrir({ javaScriptEnabled: false });
  t('E6 sin JavaScript no hay esqueleto', (await x.p.locator('html.skel-on').count()) === 0 && await x.p.locator('h1').isVisible());
  await b.close();
  process.exit(fallas ? 1 : 0);
})();
