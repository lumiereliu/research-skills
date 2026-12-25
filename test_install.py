import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
import install


class TestInstall(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)/"测试 user"/"skills"
        self.old = self.base/"save-idea"/"custom.txt"
        self.old.parent.mkdir(parents=True)
        self.old.write_text("test")

    def test_install(self):
        with self.assertRaises(SystemExit):
            install.install(self.base)
        self.assertEqual(list(self.base.iterdir()), [self.old.parent])
        install.install(self.base, backup=True)
        install.install(self.base)
        install.install(self.base, check=True)
        self.assertEqual(next(self.base.parent.glob("research-skills-backup-*/save-idea/custom.txt")).read_text(), "test")
        for n in install.NAMES:
            self.assertTrue((self.base/n/"SKILL.md").is_file())

    def test_rollback(self):
        orig = install.link
        def broken(src, dst):
            if dst == self.old.parent:
                raise OSError("expected")
            orig(src, dst)
        with patch.object(install, "link", broken), self.assertRaises(OSError):
            install.install(self.base, backup=True)
        self.assertEqual(self.old.read_text(), "test")
        self.assertEqual(list(self.base.iterdir()), [self.old.parent])


if __name__ == "__main__":
    unittest.main()
