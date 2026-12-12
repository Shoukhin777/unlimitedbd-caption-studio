# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_srt(self):
        self.assertIn("00:00:00,000 --> 00:00:01,200",run(E)["srt"])
    def test_vtt(self):
        self.assertTrue(run(E)["vtt"].startswith("WEBVTT"))
    def test_count(self):
        self.assertEqual(run(E)["cue_count"],2)
    def test_overlap(self):
        d=copy.deepcopy(E);d["cues"][1]["start_ms"]=1000;self.assertRaises(ValueError,run,d)
    def test_invalid(self):
        d=copy.deepcopy(E);d["cues"][0]["end_ms"]=0;self.assertRaises(ValueError,run,d)
    def test_escape(self):
        d=copy.deepcopy(E);d["cues"][0]["text"]="<b>text</b>";self.assertIn("&lt;b&gt;",run(d)["vtt"])
