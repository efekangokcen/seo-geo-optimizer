import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit
import briefs
import sections
import studio


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.temp = Path(tmp.name)
        self.block = json.loads((ROOT / "examples/section.json").read_text(encoding="utf-8"))

    def test_legacy_pair(self):
        self.assertEqual(sections.render(["A", "B & C"]), "<h2>A</h2><p>B &amp; C</p>")

    def test_escape_and_validate(self):
        self.block["table"]["rows"][0][0] = "<script>1</script>"
        self.assertIn("&lt;script&gt;", sections.render(self.block))
        self.block["sources"][0]["url"] = "javascript:alert(1)"
        with self.assertRaises(ValueError):
            sections.render(self.block)

    def test_table_width(self):
        self.block["table"]["rows"][0].pop()
        with self.assertRaises(ValueError):
            sections.render(self.block)

    def test_mixed_build_and_preview(self):
        src, dest = self.temp / "src", self.temp / "out"
        with redirect_stdout(io.StringIO()):
            briefs.init(src, "audio")
            path = src / "project.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["media"] = "image.jpg"
            (src / "image.jpg").write_bytes(b"fixture")
            first = data["posts"][0]
            first["sections"].append(self.block)
            path.write_text(json.dumps(data), encoding="utf-8")
            studio.build(path, dest)
            with self.assertRaises(ValueError):
                studio.build(path, dest)
        html = (dest / (first["slug"] + ".html")).read_text(encoding="utf-8")
        self.assertIn(sections.render(first["sections"][0]), html)
        for expected in ("<caption>", 'scope="col"', 'scope="row"', 'class="evidence"', "<time "):
            self.assertIn(expected, html)
        self.assertFalse(audit.audit(dest, data["origin"], preview=True)["errors"])
        self.assertTrue(audit.audit(dest, data["origin"])["errors"])

    def test_incomplete_custom_brief(self):
        with redirect_stdout(io.StringIO()):
            briefs.init(self.temp / "custom", "mobilya")
        with self.assertRaises(ValueError):
            studio.build(self.temp / "custom/project.json", self.temp / "out")

    def test_legacy_search_console(self):
        report = audit.opportunities(ROOT / "examples/queries.csv")
        self.assertEqual(len(report["positions_4_to_20"]), 5)
        self.assertEqual(report["shared_queries_for_review"], [])

    def test_archive_integrity(self):
        path = self.temp / "bad.tgz"
        path.write_bytes(b"invalid")
        with self.assertRaisesRegex(ValueError, "Unexpected Three"):
            studio.vendor(self.temp, path)

    def test_starters(self):
        def placeholder(dest, archive):
            (dest / "three.min.js").write_text("// offline test")

        archive = os.getenv("THREE_ARCHIVE")
        with patch.object(studio, "vendor", studio.vendor if archive else placeholder), redirect_stdout(io.StringIO()):
            for name in ("architecture", "fragrance", "cloud", "wind", "audio"):
                with self.subTest(name=name):
                    src, dest = self.temp / name, self.temp / (name + "-out")
                    briefs.init(src, name)
                    path = src / "project.json"
                    studio.build(path, dest, archive)
                    data = json.loads(path.read_text(encoding="utf-8"))
                    report = audit.audit(dest, data["origin"], preview=True)
                    self.assertEqual(report["errors"], [])
                    self.assertEqual(report["pages"], 1 + len(data["posts"]))
                    self.assertEqual((src / "skin.css").read_bytes(), (dest / "skin.css").read_bytes())
                    self.assertTrue((dest / ("motion.js" if name == "audio" else "stage.js")).exists())
                    if archive:
                        self.assertTrue((dest / "THREE-LICENSE.txt").exists())
