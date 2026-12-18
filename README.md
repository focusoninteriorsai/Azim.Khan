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
- Built-up areas and exact locations for Schindler and Bajaj Finance, and the area for Pernod Ricard Dehradun, were not supplied and are deliberately not stated. The supplied Bajaj logo reads “Bajaj Housing Finance” while the office signage reads “Bajaj Finance Limited”; replace `assets/logos/bajaj.png` if a Bajaj Finance logo is available.
- Client and partner logos are in `assets/logos/`; several are cropped from the FocusOn company deck.
- Project walkthroughs are linked to the FocusOn LinkedIn video feed. LinkedIn embeds require individual public post embed URLs; the company feed itself is not an embeddable video.
- The site uses the supplied profile photo and the contact details provided for this update.
- To deploy, publish the files to a static host. Set `404.html` as the custom error page and make social preview image URLs absolute once the public site URL is known.

## Checks

Run `python3 -m unittest discover -s tests -v` to check local links, image paths, contact details, portraits and on-site galleries and their no-JavaScript fallback.

Project gallery images open in an on-page viewer, with controls, keyboard arrows and swipe navigation scoped to the chosen project or collection. Without JavaScript, the galleries show full photographs inline.

Media coverage reflects what was published at the time. The exact CEO appointment effective date differs in public reporting and should be confirmed before it is stated as fact.
