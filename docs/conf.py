import os
import sys
from importlib.metadata import version as get_version

import django

sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "docs_settings")
django.setup()

project = "django-bs4"
author = "Rangertaha"
copyright = "2016, Rangertaha"
release = get_version("django-bs4")
version = ".".join(release.split(".")[:2])

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
]

myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "django": (
        "https://docs.djangoproject.com/en/stable/",
        "https://docs.djangoproject.com/en/stable/_objects/",
    ),
}

exclude_patterns = ["_build"]

html_theme = "furo"
html_title = f"django-bs4 {release}"
