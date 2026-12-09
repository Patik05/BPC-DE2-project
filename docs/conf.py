from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

project = "BPC-DE2-project"
author = "BPC-DE2 project team"
release = "1.0"

extensions = ["sphinx.ext.autodoc"]
autodoc_mock_imports = ["machine", "framebuf", "utime"]
autodoc_default_options = {
    "members": True,
    "undoc-members": False,
    "private-members": False,
    "show-inheritance": True,
}

templates_path = ["_templates"]
exclude_patterns = ["_build"]
html_theme = "alabaster"
html_static_path = []
