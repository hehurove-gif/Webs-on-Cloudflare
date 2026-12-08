/* Google Analytics 4. Pega tu ID (G-XXXXXXXXXX); vacío = no carga nada.
   Solo mide en el dominio de producción, no en local ni en workers.dev. */
(function () {
  var ID = "";
  if (!/^G-[A-Z0-9]+$/.test(ID) || !/^(www\.)?{{DOMINIO_REGEX}}$/.test(location.hostname)) { return; }

  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag("js", new Date());
  window.gtag("config", ID, { allow_google_signals: false, allow_ad_personalization_signals: false });

  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);
})();
