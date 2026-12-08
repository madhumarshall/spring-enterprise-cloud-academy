from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from academy_tools import ProgressStore
from catalog import SpringCatalog, TRACKS
from web_server import SpringServer


class SpringAcademyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = SpringCatalog()

    def test_all_requested_tracks_are_present(self) -> None:
        expected = {
            "why", "patterns", "core", "boot", "web", "data", "security", "cloud",
            "ai", "aws", "azure", "aws-sdk", "azure-sdk", "labs", "interview",
        }
        self.assertEqual(expected, set(TRACKS))
        self.assertGreaterEqual(len(self.catalog.all_topics), 65)
        for track in expected:
            self.assertGreaterEqual(len(self.catalog.topics(track)), 4)
        self.assertGreaterEqual(len(self.catalog.topics("aws-sdk")), 8)
        self.assertGreaterEqual(len(self.catalog.topics("azure-sdk")), 8)

    def test_every_topic_has_internals_code_config_and_diagram(self) -> None:
        for topic in self.catalog.all_topics:
            with self.subTest(topic=topic.id):
                for field in (
                    topic.concept, topic.why, topic.usage, topic.caution,
                    topic.java_code, topic.configuration, topic.internals,
                    topic.interview,
                ):
                    self.assertTrue(field)
                self.assertGreaterEqual(len(topic.nodes), 2)
                self.assertGreaterEqual(len(topic.edges), 1)
                self.assertTrue(topic.source.startswith("https://"))

    def test_progress_persists(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            store = ProgressStore(Path(directory))
            store.mark_studied("boot", "example")
            store.mark_reviewed("boot", "example", 4)
            reloaded = ProgressStore(Path(directory)).load()
            self.assertIn("boot:example", reloaded["studied"])
            self.assertEqual(4, reloaded["reviewed"]["boot:example"]["ratings"][0]["rating"])

    def test_cli_lists_and_formats_lesson(self) -> None:
        listed = subprocess.run(
            [sys.executable, str(ROOT / "runManually.py"), "--list", "--track", "why"],
            capture_output=True, text=True, timeout=30, check=False,
        )
        self.assertEqual(0, listed.returncode, listed.stderr)
        self.assertIn("ApplicationContext", listed.stdout)
        topic = self.catalog.topics("why")[0]
        shown = subprocess.run(
            [sys.executable, str(ROOT / "runManually.py"), "--track", topic.track, "--topic", topic.id, "--show"],
            capture_output=True, text=True, timeout=30, check=False,
        )
        self.assertEqual(0, shown.returncode, shown.stderr)
        self.assertIn("QUICK VIEW", shown.stdout)
        self.assertIn("05  SPRING / CLOUD INTERNALS", shown.stdout)
        self.assertIn("07  ARCHITECTURE DIAGRAM", shown.stdout)

    def test_browser_catalog_diagrams_and_progress(self) -> None:
        server = SpringServer(("127.0.0.1", 0))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        host, port = server.server_address
        base = f"http://{host}:{port}"
        try:
            with urllib.request.urlopen(base + "/", timeout=5) as response:
                self.assertIn("Spring Enterprise and Cloud Academy", response.read().decode("utf-8"))
            with urllib.request.urlopen(base + "/api/catalog", timeout=5) as response:
                payload = json.loads(response.read())
                self.assertEqual(len(self.catalog.all_topics), len(payload["topics"]))
                self.assertEqual(set(TRACKS), set(payload["tracks"]))
                self.assertTrue(payload["topics"][0]["diagram"]["edges"])
            topic = self.catalog.topics("boot")[0]
            request = urllib.request.Request(
                base + "/api/studied",
                data=json.dumps({"track": topic.track, "topicId": topic.id}).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=5) as response:
                self.assertIn(f"{topic.track}:{topic.id}", json.loads(response.read())["studied"])
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)
        script = (ROOT / "static" / "app.js").read_text(encoding="utf-8")
        self.assertIn("renderDiagram", script)
        self.assertIn('id="diagram"', (ROOT / "static" / "index.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
