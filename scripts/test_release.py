import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import release


class PatchReleaseTest(unittest.TestCase):
    def test_first_patch_retry_old_sha_and_next_patch(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            remote = tmp / "remote.git"
            repo = tmp / "working"
            subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
            subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
            def publish():
                subprocess.run([sys.executable, str(root / "scripts/release.py")], cwd=repo, check=True)
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            shutil.copytree(root / "plugins", repo / "plugins")
            manifest = repo / release.MANIFEST
            data = json.loads(manifest.read_text())
            data["version"] = "1.1.1"
            release.write_json(manifest, data)
            git("add", ".")
            git("commit", "-qm", "Fixture")
            git("remote", "add", "origin", str(remote))
            git("push", "-q", "origin", "main")
            source = git("rev-parse", "HEAD")
            publish()
            self.assertEqual(json.loads((repo / release.RECORD).read_text())["source"], source)
            self.assertEqual(git("rev-parse", "v1.1.2"), git("rev-parse", "HEAD"))
            git("switch", "-q", "--detach", source)
            publish()
            git("checkout", "-q", "-B", "main", "origin/main")
            git("commit", "-q", "--allow-empty", "-m", "Next production change")
            git("push", "-q", "origin", "main")
            publish()
            self.assertEqual(git("tag", "--list").splitlines(), ["v1.1.2", "v1.1.3"])
