# Azim Khan — Executive Portfolio

Static multi-page portfolio for Azim Khan and FocusOn Interiors. Open `index.html` or run `python3 -m http.server 8000` from the project directory. There is no build step or backend.

## Project and media updates

- `media.html` presents four image-led cards linking to on-site, source-linked rewritten summaries of press coverage of Azim Khan. Optimised copies of the supplied headline images are in `assets/media/`. Syndicated copies are grouped together; the company merger release is marked as advertorial context.

- `projects.html` contains selected projects, a sector filter, client logos, PMC and project partner logos, and photo collections grouped according to the supplied folders. Original photos remain in their respective folders; optimized copies are in `assets/project-photos/`.
- Client and partner logos are in `assets/logos/`; several are cropped from the FocusOn company deck.
- Project walkthroughs are linked to the FocusOn LinkedIn video feed. LinkedIn embeds require individual public post embed URLs; the company feed itself is not an embeddable video.
- The site uses the supplied profile photo and the contact details provided for this update.
- To deploy, publish the files to a static host. Set `404.html` as the custom error page and make social preview image URLs absolute once the public site URL is known.

## Checks

Run `python3 -m unittest discover -s tests -v` to check local links, image paths, contact details, portraits and on-site galleries and their no-JavaScript fallback.

Project gallery images open in an on-page viewer, with controls, keyboard arrows and swipe navigation scoped to the chosen project or collection. Without JavaScript, the galleries show full photographs inline.

Media coverage reflects what was published at the time. The exact CEO appointment effective date differs in public reporting and should be confirmed before it is stated as fact.
