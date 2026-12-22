"""Consumer-owned routing controls for the public developer CLI."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = next(parent for parent in Path(__file__).resolve().parents if (parent / ".git").exists())
ENTRY = ROOT / (
    ".github/scripts/style.py" if (ROOT / ".github/scripts/style.py").is_file() else "scripts/style.py"
)
OWNER = Path(os.environ.get("RGM_DEV_ROOT", ROOT.parent / "dev"))


class StyleRoutingTest(unittest.TestCase):
    def invoke(self, *arguments):
        return subprocess.run(
            [sys.executable, "-B", str(ENTRY), *arguments],
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=False,
        )

    def test_explicit_owner_and_local_policy(self):
        result = self.invoke("inventory", "--dev-root", str(OWNER))
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", errors="replace"))
        report = json.loads(result.stdout)
        self.assertGreater(report["eligible"], 0)
        self.assertTrue((ROOT / "config/style.json").is_file())

    def test_missing_owner_is_a_refusal_not_acquisition(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.invoke("inventory", "--dev-root", directory)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertIn(b"rgm-dev", result.stderr)

    def test_target_override_is_rejected(self):
        result = self.invoke("inventory", "--dev-root", str(OWNER), "--root", str(OWNER))
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"owned by this repository", result.stderr)


if __name__ == "__main__":
    unittest.main()
