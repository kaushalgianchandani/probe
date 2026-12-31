from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from scripts.visualize import ROOT, render
from scripts.watch import dashboard


LOG = """# Ocean
## Current decision
- Campaign: Cold start
- Stage: Benchmark
- Activity: Compare <inputs>
- Profile: One column & one control
## Inventory
| ID | Status | Branch |
|---|---|---|
| T1 | Active | Ocean > Mixing |
"""


class WatchTests(unittest.TestCase):
    def test_stage_notes(self):
        page = render(LOG, viewer=dashboard("sample", "today", "v"))
        self.assertIn("<h1>sample</h1>", page)
        self.assertIn("Benchmark · T1", page)
        self.assertIn('aria-current="step"><button type="button" class="stage" id="s-Benchmark"', page)
        self.assertIn("Compare &lt;inputs&gt;", page)
        self.assertIn("One column &amp; one control", page)
        self.assertEqual(page.count("No summary recorded"), 4)
        self.assertIn("Follow active test", page)
        self.assertNotIn("<script", render(LOG))
        old = render("## Inventory" + LOG.split("## Inventory")[1], viewer=dashboard("old", "", "v"))
        self.assertIn("Stage unrecorded", old)
        self.assertNotIn('aria-current="step"', old)

    def test_local_viewer(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "PROBE_LOG.md"
            log.write_text(LOG, encoding="utf-8")
            with subprocess.Popen([sys.executable, ROOT / "scripts/visualize.py", log, "--watch"],
                                  stdout=subprocess.PIPE, text=True) as server:
                try:
                    url = server.stdout.readline().strip()
                    self.assertTrue(url.startswith("http://127.0.0.1:"))
                    with urlopen(url, timeout=5) as response:
                        tag = response.headers["ETag"]
                        self.assertIn(b"Benchmark", response.read())
                    request = Request(url, headers={"If-None-Match": tag})
                    for target, status in [(url + "/other", 404), (Request(url, headers={"Host": "example.org"}), 404),
                                           (request, 304)]:
                        with self.assertRaises(HTTPError) as error:
                            urlopen(target, timeout=5)
                        self.assertEqual(error.exception.code, status)
                        error.exception.close()
                    log.write_text("editing")
                    with self.assertRaises(HTTPError) as error:
                        urlopen(request, timeout=5)
                    self.assertEqual(error.exception.code, 503)
                    error.exception.close()
                    log.write_text(LOG.replace("Benchmark", "Evaluate").replace("Active", "Rejected"), encoding="utf-8")
                    with urlopen(request, timeout=5) as response:
                        self.assertIn(b"Rejected", response.read())
                    self.assertEqual(list(Path(d).iterdir()), [log])
                finally:
                    server.terminate()
