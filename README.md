# Azim Khan — Executive Portfolio

Static multi-page portfolio for Azim Khan and FocusOn Interiors. Open `index.html` or run `python3 -m http.server 8000` from the project directory. There is no build step or backend.

## WordPress version (Hostinger)

`wordpress-portfolio/` packages this same site for a self-hosted WordPress install so
content can be edited in wp-admin: upload `wordpress-portfolio/azim-portfolio.zip` as a
theme, then import `wordpress-portfolio/azim-content.xml`. Step-by-step (Hinglish) setup
guide: `wordpress-portfolio/README.md`. After changing the static site, regenerate the
package with `python3 wordpress-portfolio/tools/build_package.py` (validated by
`tests/test_wordpress_package.py`).

## Project and media updates

- `media.html` presents four image-led cards linking to on-site, source-linked rewritten summaries of press coverage of Azim Khan. Optimised copies of the supplied headline images are in `assets/media/`. Syndicated copies are grouped together; the company merger release is marked as advertorial context.

- `projects.html` contains seven photographed projects (L&T Finance Mahape and Bengaluru, Luminous, Ericsson, Schindler India, Pernod Ricard India Dehradun and Bajaj Finance), a sector filter, a delivery-approach section, client logos, PMC and project partner logos, and seven photo collections (108 photographs) with descriptive alt text. Original photos remain in their respective folders (the `Pernord Ricard Dehradoon` folder name is kept as uploaded); optimized copies are in `assets/project-photos/` (`pernod-ricard/` is curated in presentation order, and `bajaj/01.webp` is the reception photo). The `LTFS 1–3` folders match the L&T Finance Bengaluru project. Cards for projects without a detail page link to their photo collection, which opens automatically.
- Schindler India, Noida (55,000 sq ft training facility) is stated per Azim Khan’s résumé. The built-up area for Bajaj Finance and the area for Pernod Ricard Dehradun were not supplied and are deliberately not stated. The supplied Bajaj logo reads “Bajaj Housing Finance” while the office signage reads “Bajaj Finance Limited”; replace `assets/logos/bajaj.png` if a Bajaj Finance logo is available.
- Client and partner logos are in `assets/logos/`; several are cropped from the FocusOn company deck.
- Project walkthroughs are linked to the FocusOn LinkedIn video feed. LinkedIn embeds require individual public post embed URLs; the company feed itself is not an embeddable video.
- The site uses the supplied profile photo and the contact details provided for this update. A second email, connect@azimkhan.me, is listed alongside kazim5942@gmail.com in a dedicated Contact card and in every page footer.
- To deploy, publish the files to a static host. Set `404.html` as the custom error page and make social preview image URLs absolute once the public site URL is known.

## Performance & smoothness (2026 update)

- **Images:** all site photography re-encoded as optimised WebP (project galleries capped at 1200px / quality 68; hero and section images quality 70–72; client logos resized to ≤320px — `assets/project-photos/` dropped from ~18MB to ~8MB). Original uploads remain untouched in their root folders.
- **Loading:** every `<img>` carries accurate `width`/`height` (no layout shift) and `decoding="async"`; below-fold images stay `loading="lazy"`; hero portraits on `index.html`/`about.html` are preloaded with `fetchpriority="high"`.
- **Motion:** homepage intro hold shortened (full 2350ms → 1150ms, with a 3.5s hard fallback); scroll reveals trigger 120px early via `IntersectionObserver` so animations are already running when sections arrive; the gallery viewer preloads neighbouring photos for instant prev/next navigation. All motion still respects `prefers-reduced-motion`.
- **Caching:** `_headers` (Netlify/Cloudflare Pages) and `.htaccess` (Apache/Hostinger) serve `/assets/*` with a 1-year immutable `Cache-Control` while HTML revalidates — repeat visits download almost nothing. GitHub Pages ignores both files harmlessly.
- The shared inline CSS/JS architecture is kept deliberately: the WordPress package builder (`wordpress-portfolio/tools/build_package.py`) assembles the theme from those blocks and validates that they stay identical across pages.

## Complete review fixes (Dec 2026)

A full review pass (every page, desktop → mobile) fixed frame-fit issues where text/icons did not sit properly inside their frames, and removed the résumé download buttons at the owner's request:

- Removed all "Download résumé" buttons/cards (Home hero + CTA, About, Contact) and the linked PDF copies (`assets/docs/`); résumé facts remain on the site. A regression test asserts no page links to a résumé PDF.
- Home stat cards and Highlights big numbers: long figures ("₹100 Cr", "20 Lakh+") no longer use `nowrap` at oversized clamps (they were clipped by card `overflow:hidden`); the unit label now sits on its own line under the number.
- Experience "Career at a glance" now uses a 5-column grid for the five roles (was 3 columns, leaving an orphan row) with shorter date tags; the tablet layout spans the current-role card. The timeline date column widened (180px → 200px, line re-centred) with a smaller date font so ranges like "Apr 2021 – Oct 2025" fit on one line.
- Hero meta strip uses equal `minmax(0,1fr)` columns (was `auto`, overflowing toward the portrait); the intro subtitle and hero eyebrow are shortened to fit mobile widths; eyebrows get smaller type/tracking under 640px.
- Shared frame hardening on every page: chips cap at container width and wrap instead of overflowing (e.g. the Contact office chip on mobile), image caption pills wrap inside their frame, the toast caps at viewport width, and icons inside frames (`link-arrow`, `.icon`, project-meta, crumbs, toast) are `flex:none` so they never shrink out of their frames.
- Contact grid switches to 2 columns so the four channels align as a clean 2×2 after the résumé card removal; expertise C.Q.E.T. letter frames centre against their text; the gallery summary "+" frame and video play glyph get optical sizing tweaks.

## Résumé updates

Content synced from `Azim_Khan_Resume (2) (1).pdf`:

- Scale: ₹100 Cr annual turnover for 3 consecutive years (20% gross margin, ~15% EBITDA, ~10% net profit), 20 lakh+ sq ft delivered in two years, 100+ projects, team of 100+, 100% key-account retention at ~80% on-time handovers.
- Five-role timeline with exact dates (Backend Operator Sep 2017 → Facility Manager → Operations Manager → Head of Operations Apr 2021 – Oct 2025 → CEO Nov 2025), RDash ERP adoption, region-wise hubs (Bengaluru South, Mumbai West, East to follow) and the ₹16.35 Cr central-kitchen value-engineering example.
- Market access: approved-vendor empanelment with JLL, M Moser, Colliers and Amazon; Vodafone and Thales orders.
- Skills depth: P&L ownership, BOQ/costing/value engineering, procurement, MEP (HVAC/VRF, FDAS, LV/ELV), NBC 2016 / IS / IEC compliance, crash programmes.
- Signature project detail: Schindler India, Noida — 55,000 sq ft training facility; Emversity added to “More programmes”.
- Education & certifications: BBA, Manipal University Jaipur (Online), 2023–2027 (expected); Strategic Planning Foundations (LinkedIn Learning, Dec 2026); IGBC Individual Membership, CII (Sep 2026 – Aug 2027, ID IGBCIM01260752). Personal website azimkhan.me added.

## Checks

Run `python3 -m unittest discover -s tests -v` to check local links, image paths, contact details, portraits and on-site galleries and their no-JavaScript fallback.

Project gallery images open in an on-page viewer, with controls, keyboard arrows and swipe navigation scoped to the chosen project or collection. Without JavaScript, the galleries show full photographs inline.

Azim Khan’s résumé records him as CEO from November 2025; the appointment was announced in January 2026 press coverage. Media coverage otherwise reflects what was published at the time.
