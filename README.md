# Farfuria zilei

Aplicație personală de slăbire și menținere (PWA), construită în jurul mâncărurilor familiei.

- `index.html` – aplicația (datele rămân doar pe telefon, în browser)
- `sw.js`, `manifest.webmanifest` – instalare pe telefon și funcționare offline
- `foods.json` – alimente obișnuite pentru gustări (kcal/100 g)
- `messages.json` – încurajările din notificări
- `scripts/notify.py` + `.github/workflows/notify.yml` – notificările de la 12:00, 16:00 și 21:00

Scanarea codurilor de bare folosește [ZXing](https://github.com/zxing-js/library) (Apache 2.0) și baza [Open Food Facts](https://world.openfoodfacts.org).
