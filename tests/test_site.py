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

    def test_gallery_links_have_no_script_fallback(self):
        for page in ROOT.glob('project-*.html'):
            with self.subTest(page=page.name):
                text = page.read_text(encoding='utf-8')
                self.assertIn('<a class="g-item', text)
                self.assertIn("event.preventDefault(); open(i)", text)

    def test_contact_details_and_no_script_navigation(self):
        for page in PAGES:
            with self.subTest(page=page.name):
                text = page.read_text(encoding='utf-8')
                self.assertIn('mailto:kazim5942@gmail.com', text)
                self.assertIn('tel:+919910565534', text)
                self.assertNotIn('info@focusoninterior.in', text)
                self.assertIn('@media(max-width:1120px){.site-header{position:relative', text)


if __name__ == '__main__':
    unittest.main()
