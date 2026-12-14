"""Exercise the published script in an invented, disposable vault."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class IndexTests(unittest.TestCase):
    def test_repeat_run_counts_only_sources_and_preserves_index_on_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            vault = Path(folder)
            for name in ("00_index", "20_derived/people", "20_derived/companies",
                         "20_derived/projects", "30_ledger", "90_system"):
                (vault / name).mkdir(parents=True)
            script = vault / "90_system/generate_index.py"
            shutil.copyfile(Path(__file__).resolve().parents[1] / "scripts/generate_index.py", script)
            ledger = vault / "30_ledger/ledger.md"
            ledger.write_text("## Open\n- [ ] Review [[index]]\n", encoding="utf-8")
            source = vault / "20_derived/projects/example.md"
            source.write_text("[gap] One missing date\n", encoding="utf-8")
            output = vault / "00_index/index.md"
            for _ in range(2):
                run = subprocess.run([sys.executable, script], capture_output=True, text=True, check=True)
                self.assertIn("1 gaps · 0 broken links", run.stdout)
                self.assertIn("Files scanned: 2 md", output.read_text(encoding="utf-8"))
            before = output.read_bytes()
            ledger.write_text("## Missing\n", encoding="utf-8")
            failed = subprocess.run([sys.executable, script], capture_output=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertEqual(output.read_bytes(), before)
