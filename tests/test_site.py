"""Lightweight regression checks for the static portfolio (no dependencies)."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted(ROOT.glob('*.html'))


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.references = []
        self.images = []
        self.image_links = []
        self.gallery_buttons = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.append(attrs['id'])
        for attr in ('href', 'src', 'data-full'):
            value = attrs.get(attr, '')
            if value and not value.startswith(('http:', 'https:', 'mailto:', 'tel:', 'data:', 'javascript:')):
                self.references.append(value)
        if tag == 'img':
            self.images.append(attrs)
        if tag == 'a' and urlsplit(attrs.get('href', '')).path.lower().endswith(('.webp', '.jpg', '.jpeg', '.png')):
            self.image_links.append(attrs['href'])
        if tag == 'button' and ('g-item' in attrs.get('class', '').split() or 'photo ' in attrs.get('aria-label', '')):
            self.gallery_buttons.append(attrs)


class StaticSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = {page.name: Document(page.read_text(encoding='utf-8')) for page in PAGES}

    def test_local_paths_and_fragments(self):
        for name, document in self.documents.items():
            for value in document.references:
                url = urlsplit(value)
                target = (ROOT / unquote(url.path)) if url.path else (ROOT / name)
                with self.subTest(page=name, reference=value):
                    self.assertTrue(target.exists(), f'Missing {value}')
                    if url.fragment and target.suffix == '.html':
                        self.assertIn(unquote(url.fragment), self.documents[target.name].ids)

    def test_no_duplicate_ids_and_all_images_have_alt(self):
        for name, document in self.documents.items():
            with self.subTest(page=name):
                self.assertEqual([], [key for key, count in Counter(document.ids).items() if count > 1])
                self.assertTrue(all('alt' in image for image in document.images))

    def test_portraits_and_home_logo_styles(self):
        home = (ROOT / 'index.html').read_text(encoding='utf-8')
        about = (ROOT / 'about.html').read_text(encoding='utf-8')
        self.assertIn('src="assets/images/azim-khan-profile-3.webp"', home)
        self.assertIn('src="assets/images/azim-khan-press.webp"', about)
        self.assertNotIn('<div class="float-chip', home)
        self.assertNotIn('<div class="portrait-line"', home)
        # Logo styling must work in normal, JavaScript-enabled browsing as well.
        self.assertIn('.marquee-track img{width:160px;height:72px', home.split('</noscript>', 1)[1])

    def test_project_gallery_stays_on_site(self):
        for page in [ROOT / 'projects.html', *ROOT.glob('project-*.html')]:
            with self.subTest(page=page.name):
                text = page.read_text(encoding='utf-8')
                self.assertIn('assets/js/gallery.js', text)
                self.assertIn('assets/css/gallery.css', text)
                self.assertIn('Full photographs are shown below', text)
                self.assertNotIn('href="assets/project-photos/', text)
                self.assertNotIn('<a class="g-item', text)
                document = self.documents[page.name]
                self.assertFalse(document.image_links)
                self.assertGreater(len(document.gallery_buttons), 0)
                self.assertTrue(all('disabled' in button and button.get('type') == 'button' for button in document.gallery_buttons))

    def test_media_navigation_and_sources(self):
        for page in PAGES:
            with self.subTest(page=page.name):
                self.assertIn('href="media.html"', page.read_text(encoding='utf-8'))
        text = (ROOT / 'media.html').read_text(encoding='utf-8')
        stories = {
            'blog-growth-built-on-delivery.html': ('growth-built-on-delivery.webp', 'rprealtyplus.com'),
            'blog-the-people-behind-the-process.html': ('the-people-behind-the-process.webp', 'medianews4u.com'),
            'blog-from-concept-to-handover.html': ('from-concept-to-handover.webp', 'commercialdesignindia.com'),
            'blog-design-vision-on-the-ground.html': ('design-vision-on-the-ground.webp', 'architectureupdate.in'),
        }
        for name, (image, source) in stories.items():
            with self.subTest(story=name):
                self.assertIn(f'href="{name}"', text)
                self.assertIn(f'assets/media/{image}', text)
                article = (ROOT / name).read_text(encoding='utf-8')
                self.assertIn(f'assets/media/{image}', article)
                self.assertIn(source, article)
                self.assertIn('href="media.html#stories"', article)
                self.assertIn('Original source', article)
        self.assertIn('advertorial', text)
        projects = (ROOT / 'projects.html').read_text(encoding='utf-8').lower()
        self.assertNotIn('roushan62.github.io/focuson', projects)
        self.assertNotIn('focusoninteriorsai.github.io/azim.khan-vcard', projects)

    def test_contact_details_and_no_script_navigation(self):
        for page in PAGES:
            with self.subTest(page=page.name):
                text = page.read_text(encoding='utf-8')
                self.assertIn('mailto:kazim5942@gmail.com', text)
                self.assertIn('mailto:connect@azimkhan.me', text)
                self.assertIn('tel:+919910565534', text)
                self.assertNotIn('info@focusoninterior.in', text)
                self.assertIn('@media(max-width:1200px){.site-header{position:relative', text)


    def test_resume_facts_and_no_download_option(self):
        checks = {
            'index.html': ['\u20b9100 Cr', '20 Lakh+ sq ft'],
            'about.html': ['November 2025', 'IGBCIM01260752', 'Strategic Planning Foundations', 'azimkhan.me'],
            'experience.html': ['Facility Manager', 'Operations Manager', 'RDash', '16.35', 'M Moser'],
            'expertise.html': ['P&amp;L ownership', 'NBC 2016', 'value engineering'],
            'highlights.html': ['\u20b9100 Cr', '20 Lakh+', '100%', 'IGBCIM01260752'],
            'projects.html': ['55,000 sq ft', 'Noida', 'Emversity', 'crash programme'],
            'contact.html': ['Bengaluru (South)'],
        }
        for name, needles in checks.items():
            text = (ROOT / name).read_text(encoding='utf-8')
            for needle in needles:
                with self.subTest(page=name, needle=needle):
                    self.assertIn(needle, text)
        for page in PAGES:
            with self.subTest(page=page.name):
                text = page.read_text(encoding='utf-8')
                self.assertNotIn('Azim-Khan-Resume.pdf', text)
                self.assertNotIn('Download résumé', text)

    def test_frame_fit_fixes_from_complete_review(self):
        home = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertNotIn('white-space:nowrap;font-size:clamp(46px', home)
        self.assertIn('repeat(3,minmax(0,1fr));justify-content:start', home)
        experience = (ROOT / 'experience.html').read_text(encoding='utf-8')
        self.assertIn('.roles{display:grid;grid-template-columns:repeat(5,minmax(0,1fr))', experience)
        self.assertIn('left:227px', experience)
        highlights = (ROOT / 'highlights.html').read_text(encoding='utf-8')
        self.assertNotIn('white-space:nowrap;font-size:clamp(54px', highlights)
        self.assertIn('.chip{display:inline-flex;max-width:100%', highlights)

    def test_images_have_dimensions_and_async_decoding(self):
        for name, document in self.documents.items():
            for image in document.images:
                with self.subTest(page=name, image=image.get('src')):
                    self.assertIn('width', image)
                    self.assertIn('height', image)
                    self.assertEqual('async', image.get('decoding'))

    def test_hero_preload_and_fast_intro(self):
        home = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertIn('<link rel="preload" as="image" href="assets/images/azim-khan-profile-3.webp"', home)
        self.assertIn('full: 1150', home)

        contact = (ROOT / 'contact.html').read_text(encoding='utf-8')
        self.assertIn('data-copy="connect@azimkhan.me"', contact)
        self.assertIn('https://azimkhan.me/', contact)

    def test_project_photo_collections_match_assets(self):
        text = (ROOT / 'projects.html').read_text(encoding='utf-8')
        for folder in ('pernod-ricard', 'schindler', 'bajaj', 'luminous', 'ltfs-1', 'ltfs-2', 'ltfs-3'):
            with self.subTest(collection=folder):
                files = sorted((ROOT / 'assets' / 'project-photos' / folder).glob('*.webp'))
                self.assertGreater(len(files), 0)
                self.assertIn(f'id="photos-{folder}"', text)
                for file in files:
                    self.assertIn(f'src="assets/project-photos/{folder}/{file.name}"', text)
        self.assertNotIn('interior view', text)
        for anchor in ('#photos-pernod-ricard', '#photos-schindler', '#photos-bajaj'):
            self.assertIn(f'href="{anchor}"', text)


if __name__ == '__main__':
    unittest.main()
