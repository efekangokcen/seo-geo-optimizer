"""Run the public commands against examples and deliberately incomplete observations."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples"


class Reports(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)

    def csv(self, data):
        path = self.tmp / "data.csv"
        path.write_text(data, encoding="utf-8-sig")
        return path

    def cli(self, tool, *args, invalid=False):
        p = subprocess.run([sys.executable, ROOT / "scripts" / (tool + ".py"), *args],
                           cwd=self.tmp, text=True, capture_output=True)
        self.assertEqual(p.returncode, 2 if invalid else 0, p.stderr)
        if invalid:
            self.assertNotIn("Traceback", p.stderr)
        else:
            return json.loads(p.stdout)

    def test_legacy_measure(self):
        first, second = self.cli("measure", EX / "answers.csv")
        self.assertEqual(first["mentioned"], {"count": 0, "percent": 0})
        self.assertEqual(second["cited"], {"count": 1, "percent": 100})
        self.assertEqual(second["distinct_prompts"], 1)

    def test_duplicate_run_rejected(self):
        data = (EX / "answers.csv").read_text()
        path = self.csv(data + data.splitlines()[1] + "\n")
        for cmd in ("measure", "citations"):
            self.cli(cmd, path, invalid=True)

    def test_sources_do_not_multiply_answers(self):
        data = (EX / "sources.csv").read_text()
        path = self.csv(data + data.splitlines()[-1].replace("/uye", "/iki") + "\n")
        result = self.cli("citations", EX / "answers.csv", "--sources", path,
                          "--insights", EX / "insights.csv")
        second = result["prompts"][1]
        self.assertEqual(second["answers"], 1)
        self.assertEqual(len(second["url_answers"]), 3)
        self.assertEqual(second["domain_answers"]["rehber.example"], 1)
        self.assertEqual(second["change"]["lost"], ["rakip.example"])
        self.assertEqual(second["change"]["added"], ["atolye.example", "rehber.example"])
        self.assertEqual(result["google_insights"][0]["share_pct"], "20-40")

    def test_unmatched_source(self):
        path = self.csv((EX / "sources.csv").read_text().replace("Denizli", "İzmir"))
        self.cli("citations", EX / "answers.csv", "--sources", path, invalid=True)

    def test_skip_unmatched_repeats(self):
        data = (EX / "answers.csv").read_text().replace(",1,0,1,1,1,", ",2,0,1,1,1,")
        result = self.cli("citations", self.csv(data))
        self.assertIsNone(result["prompts"][1]["change"])
        self.assertIsNone(result["google_insights"])

    def test_no_invented_exact_share(self):
        data = (EX / "insights.csv").read_text().replace("20-40", "30")
        self.cli("citations", EX / "answers.csv", "--insights", self.csv(data), invalid=True)

    def test_branded_split_and_peer_ctr(self):
        result = self.cli("opportunities", EX / "queries.csv", "--brand", "ATÖLYE")
        self.assertEqual(len(result["branded"]), 1)
        row = result["nonbranded"][0]
        self.assertEqual(row["query"], "Montaj dahil mi?")
        self.assertEqual(row["intent"], "scope")
        self.assertEqual(row["ctr_pct"], 0.36)
        self.assertEqual(row["peer_ctr_pct"], 3)
        self.assertIsNone(result["branded"][0]["peer_ctr_pct"])

    def test_device_and_weighting(self):
        path = self.csv("query,page,clicks,impressions,position,device\n"
                        "A,https://a.example,1,10,1,mobile\n"
                        "A,https://a.example,2,90,11,mobile\n"
                        "A,https://a.example,2,100,9,desktop\n")
        items = self.cli("opportunities", path, "--min-position", "8")["unclassified"]
        self.assertEqual(sorted(i["position"] for i in items), [9, 10])
        self.assertTrue(all(i["peer_ctr_pct"] is None for i in items))

    def test_bad_metrics(self):
        for n in ("nan", "inf", "0"):
            path = self.csv("query,page,clicks,impressions,position\nx,https://x.example,3,10,"+n)
            self.cli("opportunities", path, invalid=True)

    def test_grid_common_points_and_review_delta(self):
        report = self.cli("maps", EX / "grid.csv", "--profiles", EX / "profiles.csv")
        a, b = report["grids"]
        self.assertEqual(a["failed"], 1)
        self.assertEqual(b["top3_pct"], 66.67)
        self.assertEqual(b["matched"]["points"], 2)
        self.assertEqual(b["matched"]["after_pct"], 100)
        self.assertEqual(b["matched"]["gained"], ["A"])
        self.assertEqual(report["profiles"][1]["net_reviews"], 3)
        self.assertIsNone(report["profiles"][-1]["calls"])

    def test_grid_49(self):
        data = "date,branch,query,point,depth,status,rank\n"
        for i in range(49):
            state = "found,3" if i < 18 else "absent," if i < 45 else "error,"
            data += f"2026-01-01,B,Q,{i},20,{state}\n"
        row = self.cli("maps", self.csv(data))["grids"][0]
        self.assertEqual((row["valid"], row["failed"], row["top3_pct"]), (45, 4, 40))

    def test_grid_unknown(self):
        data = "date,branch,query,point,depth,status,rank\n2026-01-01,B,Q,0,20,error,\n"
        self.assertIsNone(self.cli("maps", self.csv(data))["grids"][0]["top3_pct"])
        self.cli("maps", self.csv(data.replace("error,", "found,21")), invalid=True)

    def test_fanout(self):
        rows = self.cli("fanout", "Tezgâh", "--alternative", "ahşap", "--need", "dar alan")
        self.assertTrue(all(r["hypothesis"] for r in rows))
        self.assertTrue({"comparison", "constraint", "limit"} <= {r["intent"] for r in rows})

    def test_authority(self):
        result = self.cli("authority", EX / "authority.csv", "--market", "TR", "--sector", "taş")
        self.assertEqual([r["domain"] for r in result["review"]], ["oda.example"])
        self.assertEqual(result["exclude"][0]["risk"], "spam")
        self.assertIsNone(result["verify"][0]["qualified"])

    def test_experiments(self):
        result = self.cli("experiments", EX / "experiments.csv")
        self.assertEqual({r["variant"]: r["delta_pp"] for r in result}, {"control": 0, "B": 2})
        data = (EX / "experiments.csv").read_text().replace(",cta,B", ",heading,B")
        self.cli("experiments", self.csv(data), invalid=True)

    def test_cited_without_source_does_not_invent_a_loss(self):
        path = self.csv((EX / "answers.csv").read_text().replace("https://atolye.example/tezgah", ""))
        result = self.cli("citations", path)["prompts"][1]
        self.assertIsNone(result["change"])
        self.assertEqual(result["warning"], "missing_cited_url")
