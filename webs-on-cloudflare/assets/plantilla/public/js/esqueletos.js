/* Esqueletos de carga: solo se activan con JS; sin JS el contenido queda a la vista.
   Se carga en <head> sin defer (para que no haya parpadeo) y como archivo aparte (por la CSP).
   Marca con data-skel cada bloque que deba mostrar esqueleto. */
(function () {
  var raiz = document.documentElement;
  var listo = false;
  raiz.classList.add("skel-on");

  function ocupado(valor) {
    var main = document.querySelector("main");
    if (!main) { return; }
    if (valor) { main.setAttribute("aria-busy", "true"); } else { main.removeAttribute("aria-busy"); }
  }
  function quitar() {
    if (listo) { return; }
    listo = true;
    raiz.classList.remove("skel-on");
    ocupado(false);
  }

  document.addEventListener("DOMContentLoaded", function () { if (!listo) { ocupado(true); } });
  window.addEventListener("load", function () {
    (document.fonts ? document.fonts.ready : Promise.resolve()).then(quitar, quitar);
  });
  setTimeout(quitar, 4000); /* tope de seguridad: nunca se quedan pegados */
})();
