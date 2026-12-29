#!/usr/bin/env python3
# ----------------------------------------------------------------
# Test: Training Template Domain Scaffold Smoke Suite
# ----------------------------------------------------------------
"""Verify Training/Template invariants, portability, and starter compilation."""

from __future__ import annotations

import ast
import importlib.util
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_comments_module():
    """Load the template comment auditor module dynamically."""
    path = ROOT / ".scripts" / "audit" / "comments.py"
    spec = importlib.util.spec_from_file_location("template_audit_comments", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load spec from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _find_compiler(candidates: tuple[str, ...]) -> str | None:
    """Return the first available compiler binary from candidates."""
    for name in candidates:
        found = shutil.which(name)
        if found:
            return found
    return None


class TrainingTemplateSmokeTests(unittest.TestCase):
    """Smoke tests for Training/Template domain contracts and starters."""

    def test_comments_auditor_ignores_articles(self) -> None:
        """Ensure audit/comments.py ignores articles/ from Environment/Template."""
        mod = _load_comments_module()
        self.assertIn("articles", mod.IGNORE_DIRS)

    def test_placeholders_preserved(self) -> None:
        """Ensure README.md and TODO.md preserve required template placeholders."""
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        todo = (ROOT / "TODO.md").read_text(encoding="utf-8")
        self.assertIn("{{PROJECT_NAME}}", readme)
        self.assertIn("{{PROJECT_DESCRIPTION}}", readme)
        self.assertIn("{{PROJECT_NAME}}", todo)
        self.assertEqual(len(todo.splitlines()), 3)

    def test_init_sh_avoids_non_portable_sed_inplace(self) -> None:
        """Ensure init.sh replaces markers without GNU-only sed -i."""
        init_sh = (ROOT / "init.sh").read_text(encoding="utf-8")
        self.assertNotIn("sed -i", init_sh)

    def test_domain_rule_and_starters_exist(self) -> None:
        """Ensure training domain rule and C/C++/Python starters are present."""
        self.assertTrue((ROOT / ".agents" / "rules" / "training-domain.md").is_file())
        for rel in ("templates/main.c", "templates/main.cpp", "templates/main.py"):
            self.assertTrue((ROOT / rel).is_file(), f"Missing starter: {rel}")
        cpp_text = (ROOT / "templates" / "main.cpp").read_text(encoding="utf-8")
        self.assertNotIn("bits/stdc++.h", cpp_text)

    def test_python_starter_syntax_and_entrypoint(self) -> None:
        """Parse templates/main.py and confirm solve/main callables exist."""
        source = (ROOT / "templates" / "main.py").read_text(encoding="utf-8")
        tree = ast.parse(source, filename="templates/main.py")
        funcs = {
            node.name for node in tree.body if isinstance(node, ast.FunctionDef)
        }
        self.assertIn("solve", funcs)
        self.assertIn("main", funcs)

    def test_compile_cpp_starter(self) -> None:
        """Compile templates/main.cpp with strict C++23 warnings-as-errors."""
        compiler = _find_compiler(("g++", "clang++"))
        if compiler is None:
            self.skipTest("No C++ compiler (g++/clang++) available in PATH")
        src = ROOT / "templates" / "main.cpp"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "main_cpp"
            res = subprocess.run(
                [
                    compiler,
                    "-std=c++23",
                    "-O2",
                    "-Wall",
                    "-Wextra",
                    "-Wconversion",
                    "-Wshadow",
                    "-Werror",
                    str(src),
                    "-o",
                    str(out),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self.assertEqual(res.returncode, 0, f"C++ compile failed:\n{res.stderr}")
            self.assertEqual(res.stderr.strip(), "")

    def test_compile_c_starter(self) -> None:
        """Compile templates/main.c with strict C23 warnings-as-errors."""
        compiler = _find_compiler(("gcc", "clang"))
        if compiler is None:
            self.skipTest("No C compiler (gcc/clang) available in PATH")
        src = ROOT / "templates" / "main.c"
        std_flag = "-std=c23"
        probe = subprocess.run(
            [compiler, std_flag, "-x", "c", "-fsyntax-only", "-"],
            input="int main(void) { return 0; }\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if probe.returncode != 0:
            std_flag = "-std=c2x"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "main_c"
            res = subprocess.run(
                [
                    compiler,
                    std_flag,
                    "-O2",
                    "-Wall",
                    "-Wextra",
                    "-Wconversion",
                    "-Wshadow",
                    "-Werror",
                    str(src),
                    "-o",
                    str(out),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self.assertEqual(res.returncode, 0, f"C compile failed:\n{res.stderr}")
            self.assertEqual(res.stderr.strip(), "")


if __name__ == "__main__":
    unittest.main()
