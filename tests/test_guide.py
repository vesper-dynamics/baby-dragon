"""Exercise the public discovery interface without reading private directories."""
from pathlib import Path
import subprocess
import unittest

GUIDE = Path(__file__).resolve().parents[1] / "scripts" / "guide"


class Guide(unittest.TestCase):
    def test_synweft_checkout_and_headless_boundaries(self):
        deps = subprocess.check_output([GUIDE, "--deps", "synweft"], text=True).splitlines()
        self.assertEqual(set(deps), {
            "synweft", "bd-editor", "bd-search", "bd-collaboration", "bd-gui", "bd-theme", "bd-git", "bd-ui",
        })
        for owner in ("bd-git", "bd-collaboration"):
            self.assertEqual(subprocess.check_output([GUIDE, "--deps", owner], text=True).splitlines(), [owner])

    def test_desktop_and_compositor_are_independent(self):
        deps = subprocess.check_output([GUIDE, "--deps", "bd-desktop"], text=True).splitlines()
        self.assertEqual(set(deps), {
            "bd-desktop", "bd-gui", "bd-theme", "bd-search", "bd-context", "bd-collaboration", "bd-praxis", "bd-ui", "bd-editor",
        })
        self.assertEqual(subprocess.check_output([GUIDE, "--deps", "bd-compositor"], text=True).splitlines(), ["bd-compositor"])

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
        self.assertIn(b"bd-editor/src/buffer/proposal.rs", page)
        self.assertNotIn(b"bd-process/src", page)

    def test_arbitrary_paths_are_rejected(self):
        result = subprocess.run([GUIDE, "../README"], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")

    def test_search_terms_are_literal(self):
        self.assertEqual(subprocess.check_output([GUIDE, "--find", "^.*$"]), b"")
