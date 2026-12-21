import sys
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import live_audit as live


def response(body="", status=200, location=None, mime="text/html"):
    return status, dict(location=location, robots="noindex", truncated=False, mime=mime), body


class Access(unittest.TestCase):
    def test_groups(self):
        rules = """User-agent: *
Disallow: /
User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
Disallow: /draft
User-agent: OAI-SearchBot
Allow: /draft/public$
"""
        self.assertFalse(live.allowed(rules, "Googlebot", "/"))
        self.assertTrue(live.allowed(rules, "OAI-SearchBot", "/"))
        self.assertTrue(live.allowed(rules, "OAI-SearchBot", "/draft/public"))
        self.assertFalse(live.allowed(rules, "Claude-SearchBot", "/draft/public"))
        self.assertFalse(live.allowed(rules, "OAI-SearchBot", "/draft/public?q"))

    def test_wildcards_and_encoding(self):
        rules = "User-agent: *\nDisallow: /*.pdf$\nDisallow: /ürün\nAllow: /a\nDisallow: /a"
        self.assertFalse(live.allowed(rules, "Googlebot", "/x/y.pdf"))
        self.assertFalse(live.allowed(rules, "Googlebot", "/%C3%BCr%C3%BCn"))
        self.assertTrue(live.allowed(rules, "Googlebot", "/a"))
        self.assertTrue(live.allowed(rules, "Googlebot", "/x/y.pdf?download"))

    @patch.object(live, "fetch")
    def test_no_simulation_when_blocked(self, fetch):
        fetch.side_effect = [
            response("User-agent: *\nDisallow: /private", mime="text/plain"),
            response(status=302, location="/private"),
            response("<script>secret()</script>"),
            response(status=302, location="/private")]
        r = live.report(Namespace(url="https://a.example/", simulate=["Googlebot"], expect="secret"))
        self.assertTrue(r["baseline"]["empty_html"])
        self.assertFalse(r["baseline"]["answer_found"])
        self.assertEqual(r["simulated"]["Googlebot"]["stopped"], "robots_or_unknown")
        self.assertEqual(fetch.call_count, 4)

    @patch.object(live, "fetch")
    def test_unknown_robots(self, fetch):
        fetch.side_effect = [response(status=429), response(status=403)]
        r = live.report(Namespace(url="https://a.example/", simulate=["PerplexityBot"], expect=None))
        self.assertIsNone(r["baseline"]["chain"][0]["allowed"]["Googlebot"])
        self.assertIsNone(r["verified_crawler_access"])
        self.assertEqual(fetch.call_count, 2)

    @patch.object(live, "fetch")
    def test_canonical_and_body(self, fetch):
        fetch.return_value = response('<head><link rel="canonical" href="/b">'
                                      '<meta name="robots" content="noindex"></head>'
                                      '<body><p>Montaj <b>dahil</b></p></body>')
        r = live.inspect("https://a.example/a", live.DEFAULT, "Montaj dahil")
        self.assertTrue(r["answer_found"])
        self.assertEqual(r["canonicals"], ["https://a.example/b"])
        self.assertEqual(r["meta"], [["robots", "noindex"]])

    @patch.object(live, "fetch")
    def test_origin_boundary(self, fetch):
        fetch.return_value = response(status=301, location="//other.example/a")
        info, _ = live.request("https://a.example/", live.DEFAULT)
        self.assertEqual(info["stopped"], "different_origin")
        self.assertEqual(fetch.call_count, 1)

    @patch.object(live, "fetch")
    def test_robots_network_error_does_not_hide_page(self, fetch):
        fetch.side_effect = [TimeoutError("timed out"), response("<p>Montaj</p>")]
        r = live.report(Namespace(url="https://a.example/", simulate=["Googlebot"], expect="Montaj"))
        self.assertTrue(r["baseline"]["answer_found"])
        self.assertIsNone(r["baseline"]["chain"][0]["allowed"]["Googlebot"])
        self.assertEqual(fetch.call_count, 2)

    def test_reject_private_addresses(self):
        with self.assertRaisesRegex(ValueError, "public hosts"):
            live.fetch("https://127.0.0.1/", live.DEFAULT)
