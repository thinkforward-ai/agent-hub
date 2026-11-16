import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "bin/install.sh"
BOOTSTRAP = ROOT / "skills/install-integration/scripts/bootstrap.sh"


class ShellSetupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = ROOT / "tmp"
        cls.created_scratch = not cls.scratch.exists()
        cls.scratch.mkdir(exist_ok=True)

    @classmethod
    def tearDownClass(cls):
        if cls.created_scratch:
            try:
                cls.scratch.rmdir()
            except OSError:
                pass

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(dir=self.scratch, prefix="shell setup ")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.home = self.root / "home space"
        self.home.mkdir()
        self.hub = self.home / ".agent-hub"
        self.commands = self.root / "commands"
        self.commands.mkdir()
        temporary = self.root / "tmp"
        temporary.mkdir()
        self.env = {
            **os.environ,
            "HOME": str(self.home),
            "FACTORY_HOME": str(self.home / "factory"),
            "DEVIN_CONFIG_HOME": str(self.home / "devin"),
            "CLAUDE_CONFIG_DIR": str(self.home / "claude"),
            "TMPDIR": str(temporary),
            "PATH": f"{self.commands}:/usr/bin:/bin",
        }
        for name in ("AGENT_HUB_HOME", "BASH_ENV", "ENV"):
            self.env.pop(name, None)
        self.executable(self.commands / "curl", """#!/bin/sh
if [ -z "${FIXTURE_ARCHIVE:-}" ]; then
    printf 'Unexpected download\\n' >&2
    exit 88
fi
for argument do destination=$argument; done
exec /bin/cp "$FIXTURE_ARCHIVE" "$destination"
""")

    def executable(self, path, body):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
        path.chmod(0o755)

    def managed(self):
        resource = self.hub / "skills/agent-hub-install-integration/scripts/bootstrap.sh"
        resource.parent.mkdir(parents=True)
        shutil.copyfile(BOOTSTRAP, resource)
        (self.hub / ".layout-v2").write_text("managed shared skills layout\n")
        (self.hub / "AGENTS.md").write_text("existing instructions\n")

    def archive(self):
        destination = self.root / "fixture.tar.gz"
        with tarfile.open(destination, "w:gz") as archive:
            for name in ("AGENTS.md", "sources.json", "skills"):
                archive.add(ROOT / name, arcname=f"agent-hub-main/{name}")
        self.env["FIXTURE_ARCHIVE"] = str(destination)

    def install(self, *arguments, success=True):
        result = subprocess.run(
            ["/bin/bash", str(INSTALLER), *arguments],
            env=self.env, cwd=ROOT, text=True, capture_output=True, timeout=15,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def shell(self, body, *, env=None):
        result = subprocess.run(
            ["/bin/bash", "--noprofile", "--norc", "-c", body],
            env=env or self.env, cwd=ROOT, text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def test_existing_setup_creates_bin_and_both_hooks(self):
        self.managed()
        self.install()
        self.assertTrue((self.hub / "bin").is_dir())
        self.assertIn("# >>> agent-hub PATH >>>", (self.home / ".profile").read_text())
        self.assertIn("# >>> agent-hub >>>", (self.home / ".bashrc").read_text())

    def test_fresh_setup(self):
        self.archive()
        self.install()
        self.assertTrue((self.hub / ".layout-v2").is_file())
        self.assertTrue((self.hub / "bin").is_dir())
        self.assertIn("# >>> agent-hub PATH >>>", (self.home / ".profile").read_text())
        self.assertTrue((self.home / "factory/skills/agent-hub-manage-skills/SKILL.md").is_file())

    def test_legacy_setup(self):
        self.archive()
        release = self.hub / "releases/0123456789abcdef"
        (release / "skills").mkdir(parents=True)
        (release / "AGENTS.md").write_text("legacy instructions\n")
        (self.hub / ".managed-by-agent-hub").write_text(
            "managed by https://github.com/thinkforward-ai/agent-hub\n"
        )
        (self.hub / "current").symlink_to("releases/0123456789abcdef")
        self.install()
        self.assertTrue((self.hub / "bin").is_dir())
        self.assertIn("# >>> agent-hub PATH >>>", (self.home / ".profile").read_text())
        self.assertTrue(list((self.hub / "backups").glob("version-*.tar.gz")))

    def test_managed_release_migration(self):
        self.managed()
        (self.hub / "AGENTS.md").unlink()
        release = self.hub / "releases/v2-0123456789abcdef"
        release.mkdir(parents=True)
        (release / "AGENTS.md").write_text("managed release instructions\n")
        (release / "skills").symlink_to(self.hub / "skills")
        (self.hub / "current").symlink_to("releases/v2-0123456789abcdef")
        for key, filename in (
            ("FACTORY_HOME", "AGENTS.md"),
            ("DEVIN_CONFIG_HOME", "AGENTS.md"),
            ("CLAUDE_CONFIG_DIR", "CLAUDE.md"),
        ):
            directory = Path(self.env[key])
            directory.mkdir()
            (directory / filename).symlink_to(self.hub / "current/AGENTS.md")
        self.install()
        self.assertTrue((self.hub / "bin").is_dir())
        self.assertIn("# >>> agent-hub PATH >>>", (self.home / ".profile").read_text())
        self.assertEqual((self.hub / "AGENTS.md").read_text(), "managed release instructions\n")

    def test_profile_precedence(self):
        for selected, others in (
            (".bash_profile", (".bash_login", ".profile")),
            (".bash_login", (".profile",)),
            (".profile", ()),
        ):
            with self.subTest(selected=selected):
                for name in (".bash_profile", ".bash_login", ".profile"):
                    (self.home / name).unlink(missing_ok=True)
                for name in (selected, *others):
                    (self.home / name).write_text(f"# original {name}\n")
                if not self.hub.exists():
                    self.managed()
                self.install()
                self.assertIn("# >>> agent-hub PATH >>>", (self.home / selected).read_text())
                for name in others:
                    self.assertEqual((self.home / name).read_text(), f"# original {name}\n")

    def test_existing_contents_missing_newline_and_backups(self):
        self.managed()
        for name in (".bashrc", ".profile"):
            (self.home / name).write_bytes(f"# preserve {name}".encode())
        self.install()
        for name in (".bashrc", ".profile"):
            original = f"# preserve {name}".encode()
            self.assertTrue((self.home / name).read_bytes().startswith(original + b"\n"))
            backups = list((self.hub / "backups").glob(f"{name}-*"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_bytes(), original)

    def test_repeat_setup_is_a_noop(self):
        self.managed()
        (self.home / ".profile").write_text("# existing profile\n")
        self.install()
        paths = [self.home / ".profile", self.home / ".bashrc", self.hub / "bootstrap.sh"]
        before = [(path.read_bytes(), path.stat().st_mtime_ns) for path in paths]
        backups = sorted((self.hub / "backups").iterdir())
        self.install()
        self.assertEqual(before, [(path.read_bytes(), path.stat().st_mtime_ns) for path in paths])
        self.assertEqual(backups, sorted((self.hub / "backups").iterdir()))

    def test_opt_out_skips_both_hooks_but_creates_bin(self):
        self.managed()
        self.install("--no-shell-hook")
        self.assertTrue((self.hub / "bin").is_dir())
        self.assertFalse((self.home / ".profile").exists())
        self.assertFalse((self.home / ".bashrc").exists())

    def test_dynamic_commands_and_children_need_no_restart(self):
        self.managed()
        self.install()
        output = self.shell("""
set -e
. "$HOME/.profile"
if command -v hub-new-probe >/dev/null 2>&1; then exit 20; fi
printf '#!/bin/sh\\nprintf "<%%s>\\\\n" "$@"\\n' >"$HOME/.agent-hub/bin/hub-new-probe"
chmod 755 "$HOME/.agent-hub/bin/hub-new-probe"
hub-new-probe "two words"
/bin/sh -c 'hub-new-probe child'
""")
        self.assertEqual(output, "<two words>\n<child>\n")

    def test_profile_path_is_exported_and_not_duplicated(self):
        self.managed()
        self.install()
        output = self.shell("""
. "$HOME/.profile"
. "$HOME/.profile"
/bin/sh -c 'printf "%s\\n" "$PATH"'
""").strip()
        self.assertEqual(output.split(":").count(str(self.hub / "bin")), 1)

    def test_fresh_login_shell_loads_profile_automatically(self):
        self.managed()
        self.install()
        self.executable(self.hub / "bin/login-probe", "#!/bin/sh\nprintf 'login\\n'\n")
        result = subprocess.run(
            ["/bin/bash", "--login", "-c", "login-probe"],
            env=self.env, cwd=ROOT, text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout, "login\n")

    def test_custom_hub_with_spaces(self):
        self.hub = self.root / "custom hub space"
        self.env["AGENT_HUB_HOME"] = str(self.hub)
        self.managed()
        self.install()
        self.executable(self.hub / "bin/custom-probe", "#!/bin/sh\nprintf 'custom\\n'\n")
        self.assertEqual(self.shell('. "$HOME/.profile"\ncustom-probe'), "custom\n")

    def test_existing_bin_contents_are_preserved(self):
        self.managed()
        self.executable(self.hub / "bin/user-command", "#!/bin/sh\nexit 0\n")
        self.install()
        self.assertEqual((self.hub / "bin/user-command").read_text(), "#!/bin/sh\nexit 0\n")

    def test_bin_file_or_symlink_collision_is_rejected(self):
        self.managed()
        entry = self.hub / "bin"
        for symlink in (False, True):
            with self.subTest(symlink=symlink):
                if symlink:
                    entry.symlink_to(self.commands, target_is_directory=True)
                else:
                    entry.write_text("unmanaged\n")
                self.install(success=False)
                self.assertFalse((self.home / ".profile").exists())
                self.assertFalse((self.home / ".bashrc").exists())
                entry.unlink()

    def test_modified_or_partial_hook_is_not_overwritten(self):
        self.managed()
        for text in (
            "# >>> agent-hub PATH >>>\n",
            "# >>> agent-hub PATH >>>\n# custom\n# <<< agent-hub PATH <<<\n",
        ):
            with self.subTest(text=text):
                (self.home / ".profile").write_text(text)
                self.install(success=False)
                self.assertEqual((self.home / ".profile").read_text(), text)
                self.assertFalse((self.home / ".bashrc").exists())
                self.assertFalse((self.hub / "bin").exists())

    def test_startup_symlink_is_not_modified(self):
        self.managed()
        target = self.root / "user-profile"
        target.write_text("unmanaged\n")
        (self.home / ".profile").symlink_to(target)
        self.install(success=False)
        self.assertEqual(target.read_text(), "unmanaged\n")
        self.assertTrue((self.home / ".profile").is_symlink())
        self.assertFalse((self.home / ".bashrc").exists())

    def test_failure_restores_both_startup_files_and_created_paths(self):
        self.managed()
        for name in (".bashrc", ".profile"):
            (self.home / name).write_text(f"# original {name}\n")
        self.executable(self.commands / "cp", """#!/bin/sh
for argument do destination=$argument; done
if [ "$destination" = "$HOME/.profile" ] && [ ! -e "$HOME/failure-injected" ]; then
    : >"$HOME/failure-injected"
    printf 'partial write' >"$destination"
    exit 73
fi
exec /bin/cp "$@"
""")
        self.install(success=False)
        for name in (".bashrc", ".profile"):
            self.assertEqual((self.home / name).read_text(), f"# original {name}\n")
        self.assertFalse((self.hub / "bin").exists())
        self.assertFalse((self.hub / "bootstrap.sh").exists())


if __name__ == "__main__":
    unittest.main()
