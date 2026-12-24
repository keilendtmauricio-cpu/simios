// Pega esto en la consola de la pantalla, o córrelo con el navegador integrado. Solo mira: no cambia nada.
// Reconoce lo que se puede medir (WCAG 2.2, nivel AA). Que salga limpio no reemplaza usar la pantalla solo con teclado.
(() => {
  const a_la_vista = e => e.checkVisibility?.({ opacityProperty: true, visibilityProperty: true }) !== false && e.getClientRects().length > 0;
  const donde = e => (e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") + [...e.classList].slice(0, 2).map(c => "." + c).join("") + " «" + (e.textContent || "").trim().replace(/\s+/g, " ").slice(0, 30) + "»");
  const texto = id => (id || "").split(/\s+/).map(i => document.getElementById(i)?.textContent || "").join(" ");
  const nombre = e => [e.getAttribute("aria-label"), texto(e.getAttribute("aria-labelledby")), [...(e.labels || [])].map(l => l.textContent).join(" "), e.textContent, e.title, e.alt,
    e.matches("input[type=submit],input[type=button],input[type=reset]") ? e.value : "", ...[...e.querySelectorAll("img[alt],svg title,[aria-label]")].map(x => x.alt || x.getAttribute("aria-label") || x.textContent)].join(" ").trim();
  const lienzo = Object.assign(document.createElement("canvas"), { width: 1, height: 1 }).getContext("2d", { willReadFrequently: true });
  const color = c => { lienzo.clearRect(0, 0, 1, 1); lienzo.fillStyle = c; lienzo.fillRect(0, 0, 1, 1); const d = lienzo.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const encima = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const luz = c => { const [r, g, b] = c.map(v => (v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const fondo = e => { const capas = []; for (let x = e; x; x = x.parentElement) { const s = getComputedStyle(x); if (s.backgroundImage !== "none") return null; const c = color(s.backgroundColor); if (c[3]) capas.push(c); if (c[3] === 1) break; } return capas.reduceRight((b, c) => encima(c, b), [255, 255, 255, 1]); };
  const todos = [...document.querySelectorAll("body *")].filter(a_la_vista);
  const control = "a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=tab],[role=checkbox],[role=menuitem],[role=switch]";
  const r = { "sin nombre (4.1.2, 3.3.2)": [], "no se llega con teclado (2.1.1)": [], "poco contraste (1.4.3)": [], "imagen sin descripción (1.1.1)": [], "muy chico para tocar; vale si está bien separado (2.5.8)": [] };
  let sinMedir = 0;
  for (const e of todos) {
    const es = e.matches(control), s = getComputedStyle(e);
    if (es && !nombre(e)) r["sin nombre (4.1.2, 3.3.2)"].push(donde(e));
    const clic = e.onclick || e.hasAttribute("onclick") || (s.cursor === "pointer" && getComputedStyle(e.parentElement).cursor !== "pointer");
    if (clic && e.tabIndex < 0 && !e.disabled && !e.closest(control + ",label") && !e.querySelector(control)) r["no se llega con teclado (2.1.1)"].push(donde(e));
    if (e.matches("img:not([alt])") && !e.closest("[aria-hidden=true]")) r["imagen sin descripción (1.1.1)"].push(donde(e) + " " + (e.src || "").slice(-30));
    const cajas = [e, ...(e.labels || [])].map(x => x.getBoundingClientRect()), caja = cajas[0];
    if (es && s.display !== "inline" && !cajas.some(c => c.width >= 23.5 && c.height >= 23.5)) r["muy chico para tocar; vale si está bien separado (2.5.8)"].push(`${donde(e)} ${Math.round(caja.width)}x${Math.round(caja.height)}`);
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) || e.disabled || e.closest("svg,[aria-disabled=true]")) continue;
    const f = fondo(e);
    if (!f) { sinMedir++; continue; }
    const [x, y] = [luz(encima(color(s.color), f)), luz(f)].sort((a, b) => b - a), c = (x + 0.05) / (y + 0.05), px = parseFloat(s.fontSize);
    if (c < (px >= 24 || (px >= 18.66 && s.fontWeight >= 700) ? 3 : 4.5)) r["poco contraste (1.4.3)"].push(`${donde(e)} ${c.toFixed(1)}:1`);
  }
  const salida = Object.fromEntries(Object.entries(r).map(([k, v]) => [k, { total: v.length, ejemplos: [...new Set(v)].slice(0, 8) }]));
  return { ...salida, "se sale de la pantalla (1.4.10)": document.documentElement.scrollWidth > innerWidth + 1, "elementos mirados": todos.length, "contraste sin medir, por fondo con imagen": sinMedir, "sin idioma declarado (3.1.1)": !document.documentElement.lang };
})();
