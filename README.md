# Ilian Web Express

- `/` : vitrine (index.html, _lib/vitrine.css, _lib/vitrine.js)
- `/exemples/<secteur>/` : sites exemples (entreprises fictives)
- `/pour/<slug>/` : aperçus préparés pour des prospects (non indexés)

## Construire
- Sources JS : `_src/scene.js` (moteur 3D three.js), `_src/vitrine.js`, `_src/site.js`
- `cd _src && npm install && node build.mjs` produit `_lib/*.js`
- Sites : `python3 _src/gen.py [slug]` lit `_src/sites/*.json`
- Images de la vitrine : `python3 _src/assets.py` (serveur local sur 8765)

Cloudflare Workers déploie chaque push sur `main` (`_src` est exclu des fichiers servis).
