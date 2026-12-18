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
- Pace Math: build `python3 sites/pacemath/build.py`, output `sites/pacemath/public`, data `sites/pacemath/data/targets.json` ([race, minutes] goal times; race is 5k, 10k, half-marathon or marathon)
- Garden Math: build `python3 sites/gardenmath/build.py`, output `sites/gardenmath/public`, data `sites/gardenmath/data/beds.json` ([length, width] raised bed sizes in feet)
- Brew Ratio: build `python3 sites/brewratio/build.py`, output `sites/brewratio/public`, data `sites/brewratio/data/methods.json` (coffee brew methods)
Every site's home page is its own design (`home_cupandgram.py` or `sites/<site>/home_page.py`, built on `sites/home.py`); the tool pages use `common.py` with the palette and fonts in `sites/deals/<site>.html`. See DESIGN.md.
