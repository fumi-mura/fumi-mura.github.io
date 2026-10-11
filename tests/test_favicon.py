import re
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
FACE = "/assets/about/face.webp"
PAGES = ["index.html", "about/index.html", "404.html"]


def link_hrefs(html, rel):
    return re.findall(rf'<link rel="{rel}" href="([^"]+)"', html)


class FaviconTests(unittest.TestCase):
    def test_face_photo_exists(self):
        self.assertTrue((REPO_ROOT / FACE.lstrip("/")).is_file())

    def test_site_pages_use_face_photo_as_icon(self):
        for page in PAGES:
            html = (REPO_ROOT / page).read_text(encoding="utf-8")
            with self.subTest(page=page):
                self.assertEqual(link_hrefs(html, "icon"), [FACE])
                self.assertEqual(link_hrefs(html, "apple-touch-icon"), [FACE])


if __name__ == "__main__":
    unittest.main()
