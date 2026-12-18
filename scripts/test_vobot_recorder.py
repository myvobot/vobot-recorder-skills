"""Offline self-test: python3 scripts/test_vobot_recorder.py"""
import tempfile
import unittest
from pathlib import Path

import vobot_recorder as vr

PHRASES = [
    {"start_time": 0, "end_time": 1000, "speaker": 1, "speaker_name": "Speaker 1", "content": "first"},
    {"start_time": 1000, "end_time": 2000, "speaker": 2, "speaker_name": "Speaker 2", "content": "second {text}"},
    {"start_time": 2000, "end_time": 3500, "speaker": 1, "speaker_name": "Speaker 1", "content": "third"},
    {"start_time": 3500, "end_time": 4200, "speaker": 2, "speaker_name": "Speaker 2", "content": "fourth"},
]
SNAPSHOT = {"phrases": PHRASES, "language": "en-US", "audio_language": "en-US", "duration_ms": 4000}


class GoldenTest(unittest.TestCase):
    def test_text_comes_from_transcript_and_duplicates_merge(self):
        rows = vr.golden_items([{"from": 0, "to": 1, "text": "ignored", "comment": "a"},
                                {"from": 0, "to": 1, "comment": "b"}], SNAPSHOT)
        self.assertEqual(rows, [{"start_time": 0, "end_time": 2000, "text": "first second {text}", "comment": "a\n\nb"}])

    def test_end_time_stays_inside_recording(self):
        self.assertEqual(vr.golden_items([{"from": 3, "to": 3, "comment": "x"}], SNAPSHOT)[0]["end_time"], 4000)

    def test_rejects_bad_spans(self):
        for item in ({"from": 0, "to": 3, "comment": "x"}, {"from": 9, "to": 9, "comment": "x"}, {"from": 0, "to": 0}):
            with self.assertRaises(vr.CliError):
                vr.golden_items([item], SNAPSHOT)


class OutlineTest(unittest.TestCase):
    def test_sections_cover_the_whole_recording(self):
        rows = vr.outline_items([{"from": 2, "to": 2, "title": "b", "points": []},
                                 {"from": 1, "to": 2, "title": "a", "points": ["p"]}], SNAPSHOT)
        self.assertEqual([(r["title"], r["start_time"], r["end_time"]) for r in rows], [("a", 0, 4000)])

    def test_rejects_too_many_sections(self):
        phrases = [dict(PHRASES[0]) for _ in range(13)]
        items = [{"from": i, "to": i, "title": str(i)} for i in range(13)]
        with self.assertRaises(vr.CliError):
            vr.outline_items(items, {**SNAPSHOT, "phrases": phrases})


class SummaryTest(unittest.TestCase):
    def test_requires_title_and_plain_lists(self):
        self.assertTrue(vr.summary_problems("no title")[0])
        self.assertTrue(vr.summary_problems("# T\n\n- [ ] todo")[0])
        self.assertFalse(vr.summary_problems("# Weekly sync\n\n- todo")[0])

    def test_title_length_depends_on_script(self):
        # CJK titles are limited by character count, other scripts by word count
        self.assertTrue(vr.summary_problems("# " + "长" * 31)[0])
        self.assertFalse(vr.summary_problems("# " + " ".join(["word"] * 12))[0])
        self.assertTrue(vr.summary_problems("# " + " ".join(["word"] * 13))[0])

    def test_outer_fence_is_removed(self):
        self.assertEqual(vr.strip_fence("```markdown\n# T\n```\n"), "# T")


class RenderTest(unittest.TestCase):
    TASK = {"id": "t", "speaker_names": {"2": "Ann"}}

    def test_summary_input_places_notes_in_time_order(self):
        text = vr.render_summary_input(self.TASK, PHRASES[:2], [(500, "note"), (9000, "last")], "en-US", False)
        self.assertEqual(text.splitlines(), ["[Speaker 1] first", "[Note] note", "[Ann] second {text}", "[Note] last"])

    def test_template_mode_only_uses_given_names(self):
        self.assertEqual(vr.render_summary_input(self.TASK, PHRASES[:2], [], "en-US", True).splitlines(),
                         ["first", "[Ann] second {text}"])

    def test_indexed_lines_and_localized_labels(self):
        self.assertEqual(vr.render_indexed(self.TASK, PHRASES[:1], "zh-CN"), "#0 00:00 [说话人1] first")

    def test_srt_and_txt(self):
        self.assertIn("00:00:01,000 --> 00:00:02,000", vr.render_srt(PHRASES))
        self.assertTrue(vr.render_txt(PHRASES).startswith("[00:00] [Speaker 1] first\n\n"))


class TransportTest(unittest.TestCase):
    def test_file_body_streams_all_parts(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.bin"
            path.write_bytes(b"middle")
            body = vr.FileBody(path, b"head-", b"-tail")
            chunks = []
            while True:
                chunk = body.read(4)
                if not chunk:
                    break
                chunks.append(chunk)
            self.assertEqual(b"".join(chunks), b"head-middle-tail")
            self.assertEqual(body.length, 16)

    def test_key_selects_node(self):
        self.assertEqual(vr.base_url(vr.parse_key("vukus_" + "a" * 80)), vr.API_HOSTS["vukus_"])
        with self.assertRaises(vr.CliError):
            vr.parse_key("vukcn_short")


if __name__ == "__main__":
    unittest.main()
