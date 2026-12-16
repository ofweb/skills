from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parents[1]
INSTALLER = REPO_ROOT / "install.py"
EXPECTED_SKILLS = sorted(
    path.parent.name
    for path in REPO_ROOT.glob("*/SKILL.md")
    if path.is_file() and not path.parent.name.startswith(".")
)


class InstallScriptTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.tools = self.root / "tools"
        self.tools.mkdir()
        vale = self.tools / "vale"
        vale.write_text("#!/bin/sh\nexit 0\n")
        vale.chmod(0o755)
        self.bin_dir = self.home / ".local" / "bin"
        self.env = dict(
            os.environ,
            HOME=str(self.home),
            PATH=os.pathsep.join([str(self.bin_dir), str(self.tools), os.environ.get("PATH", "")]),
        )

    def run_installer(
        self, *args: str, env: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(INSTALLER), *args],
            capture_output=True,
            text=True,
            env=env or self.env,
            check=False,
        )

    def test_user_wide_install_check_and_uninstall(self) -> None:
        skills_dir = self.home / ".agents" / "skills"
        other_skill = self.root / "third-party-skill"
        other_skill.mkdir()
        skills_dir.mkdir(parents=True)
        (skills_dir / "other").symlink_to(other_skill)
        (skills_dir / "design").symlink_to(REPO_ROOT / "design")

        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Pruned stale links (1): design", result.stdout)
        self.assertFalse((skills_dir / "design").exists())
        self.assertFalse((skills_dir / "design").is_symlink())
        self.assertTrue((skills_dir / "other").is_symlink())

        for name in EXPECTED_SKILLS:
            link = skills_dir / name
            self.assertTrue(link.is_symlink(), f"missing symlink for {name}")
            self.assertEqual(link.resolve(), (REPO_ROOT / name).resolve())

        prose_link = self.bin_dir / "prose-check"
        self.assertTrue(prose_link.is_symlink())
        self.assertEqual(
            prose_link.resolve(), (REPO_ROOT / "concise-prose" / "prose-check").resolve()
        )

        check = self.run_installer("--check")
        self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
        self.assertIn(f"OK: {len(EXPECTED_SKILLS)} skills installed", check.stdout)

        uninstall = self.run_installer("--uninstall")
        self.assertEqual(uninstall.returncode, 0, uninstall.stdout + uninstall.stderr)
        for name in EXPECTED_SKILLS:
            self.assertFalse((skills_dir / name).is_symlink())
        self.assertFalse(prose_link.is_symlink())
        self.assertTrue((skills_dir / "other").is_symlink())

    def test_project_install_targets_silt_and_agents_dirs(self) -> None:
        project = self.root / "my-project"
        project.mkdir()

        silt_res = self.run_installer("--project", str(project))
        self.assertEqual(silt_res.returncode, 0, silt_res.stdout + silt_res.stderr)
        self.assertTrue((project / ".silt" / "skills" / "shape").is_symlink())
        self.assertFalse((self.bin_dir / "prose-check").exists())

        silt_check = self.run_installer("--project", str(project), "--check")
        self.assertEqual(silt_check.returncode, 0, silt_check.stdout + silt_check.stderr)

        agents_res = self.run_installer("--project", str(project), "--agents")
        self.assertEqual(agents_res.returncode, 0, agents_res.stdout + agents_res.stderr)
        self.assertTrue((project / ".agents" / "skills" / "direction").is_symlink())

    def test_refuses_to_overwrite_non_repo_targets_without_force(self) -> None:
        skills_dir = self.home / ".agents" / "skills"
        skills_dir.mkdir(parents=True)
        real_dir = skills_dir / "shape"
        real_dir.mkdir()
        other = self.root / "foreign-direction"
        other.mkdir()
        (skills_dir / "direction").symlink_to(other)

        result = self.run_installer("--no-prose-check")
        self.assertEqual(result.returncode, 1)
        self.assertIn("refusing to overwrite existing file or directory", result.stderr)
        self.assertIn("refusing to overwrite symlink to another target", result.stderr)
        self.assertTrue(real_dir.is_dir() and not real_dir.is_symlink())
        self.assertEqual((skills_dir / "direction").resolve(), other.resolve())

        forced = self.run_installer("--no-prose-check", "--force")
        self.assertEqual(forced.returncode, 1)
        self.assertEqual(
            (skills_dir / "direction").resolve(), (REPO_ROOT / "direction").resolve()
        )
        self.assertTrue(real_dir.is_dir() and not real_dir.is_symlink())

    def test_check_fails_when_missing_or_stale(self) -> None:
        skills_dir = self.home / ".agents" / "skills"
        skills_dir.mkdir(parents=True)
        (skills_dir / "acceptance").symlink_to(REPO_ROOT / "acceptance")

        check = self.run_installer("--check")
        self.assertEqual(check.returncode, 1)
        self.assertIn("missing skill link", check.stdout)
        self.assertIn("stale skill link", check.stdout)
        self.assertIn("prose-check is not linked", check.stdout)


if __name__ == "__main__":
    unittest.main()
