#!/usr/bin/env python3
"""Exercise replay failure receipts with real child-process output and timeout."""

import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import replay_lean_011 as replay


class ReplayGateTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "build/proofs").mkdir(parents=True)
        (self.root / "build/proofs/RootToPhysicsManifest011j.olean").write_bytes(b"fixture")
        (self.root / "lean-toolchain").write_text(replay.TOOLCHAIN + "\n")
        (self.root / "lake-manifest.json").write_text(json.dumps({
            "packagesDir": ".lake/packages",
            "packages": [{"name": "mathlib", "rev": "b" * 40}],
        }))
        (self.root / "bin").mkdir()
        self.lake = self.root / "bin/lake"
        self.make_checker(0)
        self.environment = patch.dict(os.environ, {
            "PATH": str(self.lake.parent) + os.pathsep + os.environ["PATH"],
            "GITHUB_RUN_ID": "123", "GITHUB_RUN_ATTEMPT": "2",
            "GITHUB_REPOSITORY": "fixture/project",
        })
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.metadata = patch.object(replay, "capture", side_effect=self.capture)
        self.metadata.start()
        self.addCleanup(self.metadata.stop)

    def make_checker(self, code, delay=0):
        self.lake.write_text(
            "#!/usr/bin/env python3\n"
            "import os, sys, time\n"
            f"assert sys.argv[1:] == {replay.COMMAND[1:]!r}\n"
            "os.write(1, b'checker stdout\\n')\n"
            "os.write(2, b'checker stderr: \\xff\\n')\n"
            f"time.sleep({delay})\n"
            f"sys.exit({code})\n"
        )
        self.lake.chmod(0o755)

    def capture(self, root, command, environment):
        if command[:3] == ["git", "status", "--porcelain"]:
            return ""
        if command == ["git", "rev-parse", "HEAD"]:
            return "b" * 40 if root.name == "mathlib" else "a" * 40
        if command == ["git", "rev-parse", "HEAD^{tree}"]:
            return "c" * 40
        if command == ["lake", "env", "lean", "--version"]:
            return "Lean (version 4.33.0, x86_64-unknown-linux-gnu, Release)"
        if command[:3] == ["lake", "env", "sh"]:
            return str(self.lake)
        self.fail(f"Unexpected metadata command: {command}")

    def receipt(self):
        receipt = json.loads((self.root / "build/011-leanchecker-receipt.json").read_text())
        log = (self.root / receipt["log"]).read_bytes()
        self.assertEqual(receipt["log_sha256"], hashlib.sha256(log).hexdigest())
        return receipt, log

    def test_success_records_raw_log_and_ci_identity(self):
        self.assertEqual(replay.run(self.root, 5), 0)
        receipt, log = self.receipt()
        self.assertEqual(receipt["verdict"], "PASS")
        self.assertEqual(receipt["checker_exit_code"], 0)
        self.assertTrue(receipt["inputs_unchanged"])
        self.assertIn(b"checker stderr: \xff", log)
        self.assertEqual(receipt["ci"]["run_url"], "https://github.com/fixture/project/actions/runs/123")
        self.assertEqual(receipt["ci"]["run_attempt"], "2")

    def test_nonzero_checker_cannot_produce_pass(self):
        self.make_checker(7)
        self.assertEqual(replay.run(self.root, 5), 7)
        receipt, log = self.receipt()
        self.assertEqual(receipt["verdict"], "FAIL")
        self.assertEqual(receipt["checker_exit_code"], 7)
        self.assertIn(b"checker stdout", log)

    def test_timeout_has_failure_receipt(self):
        self.make_checker(0, delay=10)
        self.assertEqual(replay.run(self.root, 1), 124)
        receipt, log = self.receipt()
        self.assertEqual(receipt["verdict"], "FAIL")
        self.assertIsNone(receipt["checker_exit_code"])
        self.assertIn(b"exceeded 1 seconds", log)

    def test_missing_checker_replaces_stale_pass(self):
        self.assertEqual(replay.run(self.root, 5), 0)
        with patch.object(replay.shutil, "which", return_value=None):
            self.assertNotEqual(replay.run(self.root, 5), 0)
        receipt, log = self.receipt()
        self.assertEqual(receipt["verdict"], "FAIL")
        self.assertIsNone(receipt["checker_exit_code"])
        self.assertNotIn(b"checker stdout", log)

    def test_missing_compiled_target_fails_before_replay(self):
        (self.root / "build/proofs/RootToPhysicsManifest011j.olean").unlink()
        self.assertNotEqual(replay.run(self.root, 5), 0)
        receipt, log = self.receipt()
        self.assertEqual(receipt["verdict"], "FAIL")
        self.assertIsNone(receipt["checker_exit_code"])
        self.assertNotIn(b"checker stdout", log)


if __name__ == "__main__":
    unittest.main()
