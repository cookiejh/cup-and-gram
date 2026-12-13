# Cup & Gram

Static kitchen conversion site.

- Build: `python3 build.py` (output in `public/`)
- Cloudflare Pages: build command `python3 build.py`, output directory `public`
- Env: `SITE_URL`, `ADSENSE_CLIENT`
- Add pages: append to `data/ingredients.json`

## Other sites in `sites/`
Each folder is its own Cloudflare Pages project (shared engine: `sites/common.py`, `sites/base.css`).
- Room Math: build `python3 sites/roommath/build.py`, output `sites/roommath/public`, data `sites/roommath/data/rooms.json`
- Paw Math: build `python3 sites/pawmath/build.py`, output `sites/pawmath/public`, data `sites/pawmath/data/breeds.json`
- Yarn & Yard: build `python3 sites/yarnandyard/build.py`, output `sites/yarnandyard/public`, data `sites/yarnandyard/data/projects.json`
