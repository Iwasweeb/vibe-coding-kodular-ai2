from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def run_script(script_name: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / script_name), *args],
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )


def write_minimal_project(project_dir: Path) -> None:
    package_dir = project_dir / "src" / "appinventor" / "ai_test" / "VibeDemo"
    package_dir.mkdir(parents=True)
    (project_dir / "youngandroidproject").mkdir(parents=True)
    (project_dir / "assets").mkdir()

    (project_dir / "youngandroidproject" / "project.properties").write_text(
        "name=VibeDemo\nmain=appinventor.ai_test.VibeDemo.Screen1\n",
        encoding="utf-8",
    )
    (project_dir / "assets" / "logo.txt").write_text("demo asset\n", encoding="utf-8")
    (package_dir / "Screen1.scm").write_text(
        """#|
$JSON
{
  "Properties": {
    "$Name": "Screen1",
    "$Type": "Form",
    "$Components": [
      {
        "$Name": "TitleLabel",
        "$Type": "Label"
      }
    ]
  }
}
|#
""",
        encoding="utf-8",
    )
    (package_dir / "Screen1.bky").write_text(
        """<xml xmlns="https://developers.google.com/blockly/xml">
  <block type="component_event" id="event1"></block>
</xml>
""",
        encoding="utf-8",
    )


class AiaScriptsTest(unittest.TestCase):
    def test_pack_inspect_unpack_cycle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            project_dir = tmp_path / "project"
            project_dir.mkdir()
            write_minimal_project(project_dir)

            aia_path = tmp_path / "demo.aia"
            run_script("pack_aia.py", str(project_dir), str(aia_path))
            self.assertTrue(zipfile.is_zipfile(aia_path))

            summary_path = tmp_path / "summary.json"
            run_script("inspect_aia.py", str(aia_path), "--output", str(summary_path))
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            self.assertEqual(summary["screen_count"], 1)
            self.assertEqual(summary["screens"][0]["name"], "Screen1")
            self.assertTrue(summary["screens"][0]["scm_valid_json"])
            self.assertTrue(summary["screens"][0]["bky_valid_xml"])
            self.assertIn("assets/logo.txt", summary["assets"])

            unpacked_dir = tmp_path / "unpacked"
            run_script("unpack_aia.py", str(aia_path), str(unpacked_dir))
            self.assertTrue((unpacked_dir / "youngandroidproject" / "project.properties").exists())


if __name__ == "__main__":
    unittest.main()
