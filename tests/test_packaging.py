import importlib.metadata

import django_bs4


def test_installs_next_to_beautifulsoup():
    # BeautifulSoup owns the top-level bs4 package.
    from bs4 import BeautifulSoup

    soup = BeautifulSoup("<p class='x'>hi</p>", "html.parser")
    assert soup.p["class"] == ["x"]
    files = importlib.metadata.files("django-bs4") or []
    assert not [f for f in files if f.parts[0] == "bs4"]


def test_version_matches_metadata():
    assert django_bs4.__version__ == importlib.metadata.version("django-bs4")
