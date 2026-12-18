# Design (December 2026 redesign)

Each of the seven sites now has its own look, dealt with the tasteskill design kit. The home page of
each site is its own designed page; the tool and chart pages keep their one-column layout but take the
same palette, fonts and logo colours.

| Site | Palette | Type | Home page |
|---|---|---|---|
| Cup & Gram | cream and terracotta (#FFFBEB, accent #9A3412; ui-ux-pro-max Recipe & Cooking) | Funnel Display and Funnel Sans | `home_cupandgram.py` |
| Room Math | warm grey and amber (#FAF5F2, accent #B45309; ui-ux-pro-max Home & Interior) | Instrument Sans | `sites/roommath/home_page.py` |
| Paw Math | mint and deep teal (#F0FDFA, accent #0F766E; ui-ux-pro-max Veterinary) | Geist | `sites/pawmath/home_page.py` |
| Yarn & Yard | blush and wool red (#FEF2F2, accent #B91C1C; ui-ux-pro-max warm craft) | Urbanist | `sites/yarnandyard/home_page.py` |
| Pace Math | three-stones (stone #eeecea, olive accent #5c6b54) | Geist | `sites/pacemath/home_page.py` |
| Garden Math | clay-pine (warm soil #efe9e0, pine accent #2e5b44) | Geist | `sites/gardenmath/home_page.py` |
| Brew Ratio | flour-terracotta (off-white #f6f1e7, terracotta accent #a3472b) | Onest | `sites/brewratio/home_page.py` |

How it fits together:

- `sites/deals/<site>.html` holds each site's fonts link and `:root` palette. `sites/theme.py` reads it
  for the inner pages (`sites/base.css` and Cup & Gram's own CSS in `build.py`).
- `sites/home.py` is the shared home page shell (head, nav, footer, live calculator frame).
- `sites/kit/assets` is the design kit's CSS and JS, copied unchanged into each site's `public/assets`.
  Do not edit these files.
- `static/<site>/` holds the favicon, share image, photographs and photo credits page, copied into
  each site's output.
- The photographs are Wikimedia Commons stand-ins, credited on `/credits.html`. Replace them with
  your own photographs when you have them.

The scheduled page-adding task only adds data and tool pages; it does not need to touch any of this.

---

# Measured Warmth

A design philosophy for tools that live in the kitchen: exact, but never cold.

**Space and form.** Every page is set like a well-kept recipe card: one generous column, wide margins, and nothing that does not earn its place. Forms are soft-cornered and calm. The one shape that repeats is the tick mark, the quiet line of a measuring cup or ruler. It appears as a thin band under headings and along edges, so precision shows up as rhythm, not decoration. The whole system should feel meticulously crafted, the product of someone who has measured flour thousands of times.

**Color and material.** The ground is warm paper cream, never pure white. Ink is a deep brown-black, softer than black. One accent carries meaning: a baked terracotta, used only for answers, links and the single most important number on the page. A muted sage supports it in small doses. Painstaking restraint matters here: if a second accent is ever needed, the design has failed.

**Scale and rhythm.** Numbers are the heroes. The answer to every question is set large in a confident serif with tabular figures, so the eye lands on it before anything else. Labels are small, light and exact, like markings on glassware. Tables breathe with even row heights and right-aligned figures that line up like a ledger. The contrast between the enormous answer and whisper-quiet labels is the signature, and it must be executed with master-level care.

**Composition and hierarchy.** Answer first, chart second, context third. A reader with flour on their hands should find the number in under a second on a phone. Everything else (notes, other ingredients, links) steps back in weight and color. Every alignment, every gap, every border is the result of patient refinement; the finished page should look as though it took countless hours, because the craft is in what was removed.
