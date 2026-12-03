"""Generated distribution fidelity and boundary tests in isolated repository copies."""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import tomllib
import unittest
from unittest import mock
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import export as exp
import validate as val


class ExportIntegrity(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.repo = self.base / "repository"
        self.repo.mkdir()
        for directory in (".agents/skills", "agents/portable-definitions", "workflows", "tools", "references", "templates", "documentation", "fixtures/examples"):
            shutil.copytree(ROOT / directory, self.repo / directory,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for name in ("VERSION", "AGENTS.md", "LICENSE", "README.md", "requirements.lock", ".codex/config.toml", "registry/dependencies.json"):
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, self.repo / name)
        self.patch_export = mock.patch.object(exp, "ROOT", self.repo)
        self.patch_validate = mock.patch.object(val, "ROOT", self.repo)
        self.patch_export.start()
        self.patch_validate.start()
        self.addCleanup(self.patch_export.stop)
        self.addCleanup(self.patch_validate.stop)
        self.build()

    def build(self):
        with contextlib.redirect_stdout(io.StringIO()):
            exp.build()

    def test_generated_roles_and_portable_files_contain_canonical_bodies(self):
        roles = json.loads((self.repo / "registry/agents.json").read_text(encoding="utf-8"))["agents"]
        portable_roles = (self.repo / "exports/chatgpt/CHATGPT_AGENT_REGISTRY.md").read_text(encoding="utf-8")
        for role in roles:
            with self.subTest(role=role["name"]):
                original = (self.repo / role["source"]).read_text(encoding="utf-8")
                native = tomllib.loads((self.repo / role["native_config"]).read_text(encoding="utf-8"))
                self.assertEqual(native["name"], role["name"])
                self.assertEqual(native["developer_instructions"], original)
                self.assertIn(original, portable_roles)
        core = (self.repo / "exports/chatgpt/CHATGPT_CORE_SKILLS.md").read_text(encoding="utf-8")
        for source in (self.repo / ".agents/skills").glob("*/SKILL.md"):
            self.assertIn(source.read_text(encoding="utf-8"), core)
        for source in (self.repo / "references").glob("*.md"):
            self.assertIn(source.read_text(encoding="utf-8"), core)
        self.assertEqual(val.validate()["status"], "PASS")

    def test_repeated_build_produces_identical_archive_bytes(self):
        before = {p.name: p.read_bytes() for p in (self.repo / "exports").glob("*.zip")}
        self.assertEqual(len(before), 3)
        self.build()
        after = {p.name: p.read_bytes() for p in (self.repo / "exports").glob("*.zip")}
        self.assertEqual(after, before)

    def test_pcr_skill_and_executable_resources_ship_together(self):
        import subprocess
        package = self.repo/'plugins/academic-research-framework'
        registry = json.loads((self.repo/'registry/skills.json').read_text())
        self.assertEqual(next(s for s in registry['skills'] if s['name']=='pcr-bench-sheet')['operation'], 'pcr-bench')
        for name in ('tools/pcr_bench.py','tools/pcr_bench_pdf.py','references/pcr-bench-sheet.md',
                     'fixtures/examples/pcr-bench-single.json','fixtures/examples/pcr-bench-multiple.json'):
            self.assertEqual((package/name).read_text(encoding='utf-8'),(self.repo/name).read_text(encoding='utf-8'))
        command = [sys.executable,'-B',str(package/'tools/arf.py'),'analyze','pcr-bench',str(package/'fixtures/examples/pcr-bench-single.json')]
        ran = subprocess.run(command,cwd=self.base,capture_output=True,text=True)
        self.assertEqual(ran.returncode,0,ran.stderr)
        self.assertEqual(json.loads(ran.stdout)['result']['reaction_count'],8)

    def test_changed_skill_requires_regeneration(self):
        path = next((self.repo / ".agents/skills").glob("*/SKILL.md"))
        path.write_text(path.read_text(encoding="utf-8") + "\nAdditional reviewed scientific limitation.\n", encoding="utf-8")
        got = val.validate()
        self.assertEqual(got["status"], "FAIL")
        self.assertTrue(any("stale" in p or "hash" in p for p in got["problems"]))

    def test_claude_roles_preload_assigned_skills_and_preserve_bodies(self):
        roles=json.loads((self.repo/"registry/agents.json").read_text())["agents"]
        portable=(self.repo/"exports/claude/CLAUDE_AGENT_REGISTRY.md").read_text(encoding="utf-8")
        for role in roles:
            original=(self.repo/role["source"]).read_text(encoding="utf-8")
            native=(self.repo/".claude/agents"/(role["name"].replace("_","-")+".md")).read_text(encoding="utf-8")
            header,body=native[4:].split("\n---\n\n",1)
            self.assertEqual(body,original)
            self.assertIn(original,portable)
            self.assertEqual(header.split("skills:\n",1)[1].splitlines(),["  - "+s for s in role["skills"]])
            self.assertNotIn("permissionMode",header)

    def test_modified_claude_skill_is_detected(self):
        path=next((self.repo/".claude/skills").glob("*/SKILL.md"))
        path.write_text(path.read_text(encoding="utf-8")+"\nTampered\n",encoding="utf-8")
        self.assertEqual(val.validate()["status"],"FAIL")

    def test_unexpected_claude_file_is_not_packaged(self):
        path=self.repo/"exports/claude/private.txt"
        path.write_text("Synthetic unexpected content",encoding="utf-8")
        with self.assertRaises(ValueError):
            self.build()

    def test_historical_archive_does_not_invalidate_current_release(self):
        archive = self.repo / "exports/chatgpt-arf-0.0.0.zip"
        with zipfile.ZipFile(archive, "w") as handle:
            handle.writestr("historical.txt", "Previous release")
        self.assertEqual(val.validate()["status"], "PASS")

    def test_missing_current_archive_is_reported(self):
        (self.repo / f"exports/chatgpt-arf-{exp.VERSION}.zip").unlink()
        result = val.validate()
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("missing current archive" in item for item in result["problems"]))

    def test_changed_template_requires_regeneration(self):
        path = self.repo / "templates/claim-evidence.csv"
        path.write_text(path.read_text(encoding="utf-8") + "synthetic-new-row\n", encoding="utf-8")
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_changed_setup_script_requires_regeneration(self):
        path = self.repo / "tools/setup.ps1"
        path.write_text(path.read_text(encoding="utf-8") + "\n# Reviewed setup amendment\n", encoding="utf-8")
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_modified_native_role_is_detected(self):
        path = next((self.repo / ".codex/agents").glob("*.toml"))
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("developer_instructions = ", 'developer_instructions = "tampered"\nunused_original = ', 1), encoding="utf-8")
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_modified_packaged_tool_is_detected(self):
        path = self.repo / "plugins/academic-research-framework/tools/arf.py"
        path.write_text("raise RuntimeError('synthetic corrupted package')\n", encoding="utf-8")
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_unexpected_package_file_is_not_silently_accepted(self):
        path = self.repo / "plugins/academic-research-framework/unexpected.py"
        path.write_text("# Unexpected third-party content; never executed.\n", encoding="utf-8")
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_unexpected_native_role_is_detected(self):
        path = self.repo / ".codex/agents/obsolete-role.toml"
        path.write_text('name = "obsolete_role"\ndescription = "Stale fixture role"\ndeveloper_instructions = "Obsolete"\n', encoding="utf-8")
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_unexpected_chatgpt_file_cannot_become_accepted_bundle_member(self):
        path = self.repo / "exports/chatgpt/unexpected-private-fixture.txt"
        path.write_text("Synthetic marker only; unexpected content must not be silently bundled.\n", encoding="utf-8")
        try:
            self.build()
        except ValueError:
            return
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_valid_zip_with_wrong_payload_is_detected(self):
        path = self.repo / "exports" / f"plugin-arf-{exp.VERSION}.zip"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("plugin.json", '{"name":"unrelated-content"}')
        self.assertEqual(val.validate()["status"], "FAIL")

    def test_unsafe_skill_name_cannot_write_outside_repository(self):
        path = next((self.repo / ".agents/skills").glob("*/SKILL.md"))
        original_name = path.parent.name
        escaped = self.base / "escaped-skill"
        content = path.read_text(encoding="utf-8")
        content = content.replace("name: " + original_name, "name: " + json.dumps(str(escaped)), 1)
        path.write_text(content, encoding="utf-8")
        with self.assertRaises(ValueError):
            self.build()
        self.assertFalse(escaped.exists())

    def test_redirected_nested_output_is_rejected_if_symlinks_supported(self):
        directory = self.repo / "exports/chatgpt"
        outside = self.base / "outside-output"
        outside.mkdir()
        backup = self.repo / "exports/chatgpt-original"
        directory.rename(backup)
        try:
            directory.symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            backup.rename(directory)
            self.skipTest("Host does not permit unprivileged directory symlink creation; path-redirection code review remains required")
        with self.assertRaises(ValueError):
            self.build()
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
