import json
import unittest
from scripts import build, watch

class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.item=json.loads(build.read(build.ROOT/"collection/gsap-flip-focus.json"))
    def test_index(self):
        rows,cards=build.load()
        self.assertGreaterEqual(len(rows)-len(cards),1807)
        self.assertEqual(len({r["id"] for r in rows}),len(rows))
        self.assertGreaterEqual(sum("text" in r for r in rows),636)
    def test_trackers(self):
        self.assertEqual(build.canonical("https://www.example.org/a/?utm_source=dot#one"),build.canonical("https://example.org/a#one"))
        self.assertNotEqual(build.canonical("https://example.org/a#two"),build.canonical("https://example.org/a#one"))
    def test_repeated(self):
        seen=set(),set(),set()
        build.validate(self.item,self.item["id"],*seen)
        for upd in [{"id":"same-title","url":"https://example.org/a"},{"id":"same-source","title":"另一個名稱","url":self.item["url"]+"?utm_source=muse"}]:
            with self.assertRaises(ValueError):
                build.validate({**self.item,**upd},upd["id"],*seen)
    def test_bad(self):
        for upd in [{"url":"file:///test"},{"url":"https://example.org/a?token=tmp"},{"steps":["單一步驟"]},{"status":"未知"},{"checked":"2025-02-30"},{"title":"<script>"},{"title":"a\nb"}]:
            with self.subTest(upd=upd),self.assertRaises(ValueError):
                build.validate({**self.item,**upd},self.item["id"],set(),set(),set())
    def test_watch(self):
        self.assertEqual(watch.render(lambda r:("v1","2026-01-01")).count("releases/tag/v1"),5)
        def unavailable(repo):
            raise OSError("offline")
        with self.assertRaises(OSError):
            watch.render(unavailable)
