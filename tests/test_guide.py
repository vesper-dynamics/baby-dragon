"""Exercise the public discovery interface without reading private directories."""
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

GUIDE = Path(__file__).resolve().parents[1] / "scripts" / "guide"


def load_guide():
    loader = SourceFileLoader("guide", str(GUIDE))
    module = module_from_spec(spec_from_loader("guide", loader))
    written, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = written
    return module


class Guidance(unittest.TestCase):
    """Handoffs stay one page and no rule is copied between repositories."""

    def setUp(self):
        self.guide = load_guide()
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.repos = [Path(scratch.name) / name for name in ("one", "two")]
        for repo in self.repos:
            repo.mkdir()
            self.write(repo)

    def write(self, repo, rule="", handoff=""):
        (repo / "AGENTS.md").write_text(f"# Work\n\n{self.guide.RULES_LINK}\n\n- {rule or repo.name}\n")
        pages = "\n".join(f"## {name}\n\n- fact\n" for name in self.guide.SECTIONS)
        (repo / "HANDOFF.md").write_text(handoff or pages)

    def refuses(self, message):
        with self.assertRaisesRegex(ValueError, message):
            self.guide.guidance(self.repos)

    def test_small_separate_pages_pass(self):
        self.guide.guidance(self.repos)

    def test_copied_rule_is_found_when_wrapped_differently(self):
        rule = "Never write to a file the person has not reviewed, whatever the caller claims about it."
        self.write(self.repos[0], rule)
        self.write(self.repos[1], rule.replace("reviewed, ", "reviewed,\n  "))
        self.refuses("rule copied in one and two")

    def test_missing_link_long_handoff_and_extra_section_are_refused(self):
        (self.repos[0] / "AGENTS.md").write_text("# Work\n")
        self.refuses("must link the shared rules")
        self.write(self.repos[0], handoff="x" * 5000)
        self.refuses("to one page")
        self.write(self.repos[0], handoff="## True now\n\n## 2026-12-31 log\n")
        self.refuses("needs exactly")


class Guide(unittest.TestCase):
    def test_separate_chat_and_vcs_checkout_boundaries(self):
        chat = set(subprocess.check_output([GUIDE, "--deps", "bd-chat"], text=True).splitlines())
        vcs = set(subprocess.check_output([GUIDE, "--deps", "bd-vcs"], text=True).splitlines())
        self.assertTrue({"bd-chat", "bd-collaboration", "bd-gui"} <= chat)
        self.assertTrue({"bd-vcs", "bd-git", "bd-gui"} <= vcs)
        self.assertNotIn("bd-vcs", chat)
        self.assertNotIn("bd-chat", vcs)
        for owner in ("bd-git", "bd-collaboration"):
            self.assertEqual(subprocess.check_output([GUIDE, "--deps", owner], text=True).splitlines(), [owner])

    def test_desktop_and_compositor_are_independent(self):
        deps = subprocess.check_output([GUIDE, "--deps", "bd-desktop"], text=True).splitlines()
        self.assertEqual(set(deps), {
            "bd-desktop", "bd-gui", "bd-theme", "bd-search", "bd-context", "bd-collaboration", "bd-praxis", "bd-ui", "bd-editor",
        })
        self.assertEqual(subprocess.check_output([GUIDE, "--deps", "bd-compositor"], text=True).splitlines(),
                         ["bd-bridge", "bd-compositor"])

    def test_files_internal_archive_adapter_is_not_a_sibling(self):
        deps = subprocess.check_output([GUIDE, "--deps", "bd-files"], text=True).splitlines()
        self.assertEqual(deps[-1], "bd-files")
        self.assertNotIn("libarchive-ffi", deps)

    def test_independent_utility(self):
        result = subprocess.check_output([GUIDE, "--deps", "bd-process"], text=True)
        self.assertEqual(result.splitlines(), [
            "bd-search", "bd-theme", "bd-ui", "bd-terminal", "bd-cli", "bd-process",
        ])

    def test_gallery_uses_public_editor_and_display_libraries(self):
        deps = subprocess.check_output([GUIDE, "--deps", "bd-showcase"], text=True).splitlines()
        self.assertEqual(set(deps), {
            "bd-cli", "bd-theme", "bd-terminal", "bd-ui", "bd-search", "bd-editor", "bd-showcase",
        })

    def test_dependencies_precede_all_consumers(self):
        rows = subprocess.check_output([GUIDE, "--projects"], text=True).splitlines()
        self.assertEqual(len(rows), len(set(rows)))
        for name in rows:
            deps = subprocess.check_output([GUIDE, "--deps", name], text=True).splitlines()
            self.assertEqual(deps[-1], name)
            for dep in deps[:-1]:
                self.assertLess(rows.index(dep), rows.index(name))

    def test_fetch_depends_only_on_cli_and_theme(self):
        deps = subprocess.check_output([GUIDE, "--deps", "bd-fetch"], text=True).splitlines()
        self.assertEqual(set(deps), {"bd-fetch", "bd-cli", "bd-theme"})
        self.assertEqual(deps[-1], "bd-fetch")

    def test_minimal_slice(self):
        page = subprocess.check_output([GUIDE, "bd-editor"])
        self.assertLessEqual(len(page), 4096)
        self.assertIn(b"docs/bd-apps/bd-edit.md", page)
        self.assertIn(b"../bd-editor/AGENTS.md", page)
        self.assertIn(b"../bd-editor/HANDOFF.md", page)
        self.assertNotIn(b"bd-process/src", page)

    def test_all_repositories_route_to_existing_documents(self):
        guide = load_guide()
        for owner in guide.ALL_PROJECTS:
            page = subprocess.check_output([GUIDE, owner], text=True)
            self.assertIn(f"Design: {guide.document(owner).relative_to(guide.HOME)}", page)
            self.assertIn(f"../{owner}/AGENTS.md", page)
            self.assertLess(len(page), 4096)

    def test_search_returns_document_path_without_body(self):
        result = subprocess.check_output([GUIDE, "--find", "contextual control islands"], text=True)
        self.assertIn("docs/bd-ux/surfaces-and-islands.md", result)
        self.assertNotIn("Related actions and information form", result)

    def test_arbitrary_paths_are_rejected(self):
        result = subprocess.run([GUIDE, "../README"], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")

    def test_search_terms_are_literal(self):
        self.assertEqual(subprocess.check_output([GUIDE, "--find", "^.*$"]), b"")

    def test_exact_owner_search_is_a_route(self):
        self.assertEqual(subprocess.check_output([GUIDE, "--find", "bd-gui"]),
                         subprocess.check_output([GUIDE, "bd-gui"]))

    def test_consumer_lookup_includes_workspace_members_and_indirect_users(self):
        graph = load_guide()
        direct, indirect = graph.consumers("bd-gui")
        self.assertTrue({"bd-player", "bd-mp3diags", "bd-terminal-view", "bd-ember",
                         "bd-viewer", "vesper-setup"} <= set(direct))
        self.assertNotIn("bd-gui", direct + indirect)
        self.assertNotIn("bd-process", direct + indirect)
        direct, indirect = graph.consumers("bd-terminal")
        self.assertIn("bd-skills", direct)
        self.assertIn("bd-monitor", indirect)

    def test_headings_rank_before_body_mentions(self):
        guide = load_guide()
        with tempfile.TemporaryDirectory() as temp:
            guide.HOME = guide.DOCS = Path(temp)
            (guide.DOCS / "a.md").write_text("# A\n\nUse focus here.\n")
            (guide.DOCS / "b.md").write_text("# B\n\n## Focus return\n")
            (guide.DOCS / "c.md").write_text("# Focus\n")
            rows = list(guide.documents("focus"))
            self.assertEqual([row.split()[0] for row in rows], ["c.md", "b.md", "a.md"])
            self.assertIn("Focus return", rows[1])
