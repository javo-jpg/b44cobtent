# Herramientas de render B44

- `render/g.py`: plantillas HTML (revista, marco, split, texto, pasos, mosaico, hecho, hecho_portada, cuadro, centro, story, story_full) y render con Playwright. Rutas esperadas: assets en `/home/claude/dic/a`, fotos en `/home/claude/dic/src/{sp,tg,rp}`.
- `render/content.py`: piezas de diciembre 2026 (copy + slides). `render.py` las renderiza a `2026-12/`.
- `render/reels.py`: overlays y frames de reels; `caie_build.sh` + `caie_overlays.py`: reel fast-forward de CAIE.
- `render/calls.py`: arma las llamadas de Metricool a partir de `manifest.json`.
- `render/renueva_book.html`: oferta Renueva tu Book (PDF carta con Playwright `page.pdf`).
- `assets/`: logos B44 (negro, crema, blanco, amarillo) y Everett Regular.

Para usar en una sesión nueva: copiar `assets/` a `/home/claude/dic/a`, instalar Montserrat (fc-list) y Playwright, y traer fotos fuente del Drive/OneDrive.
