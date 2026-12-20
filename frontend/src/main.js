import "./main.css";

import "@fontsource-variable/plus-jakarta-sans";
import Alpine from "alpinejs";
import "basecoat-css/all";
import htmx from "htmx.org";
import { createIcons } from "lucide";

import * as icons from "./icones.js";

import { scanQr } from "./scan.js";

window.htmx = htmx;
window.Alpine = Alpine;

// Jeton CSRF ajouté à chaque requête HTMX (lu dans la balise meta du gabarit de base)
document.addEventListener("htmx:configRequest", (evenement) => {
  const jeton = document.querySelector('meta[name="csrf-token"]')?.content;
  if (jeton) evenement.detail.headers["X-CSRFToken"] = jeton;
});

const dessinerIcones = () => createIcons({ icons, attrs: { "stroke-width": 1.75 } });
document.addEventListener("DOMContentLoaded", dessinerIcones);
document.addEventListener("htmx:afterSettle", dessinerIcones);

Alpine.data("scanQr", scanQr);
Alpine.start();
