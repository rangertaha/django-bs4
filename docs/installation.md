# Installation

django-bs4 needs Python 3.12 or later and Django 5.2 or later.

Install it from GitHub:

```bash
pip install git+https://github.com/rangertaha/django-bs4
```

Then add `django_bs4` to `INSTALLED_APPS` in your `settings.py`:

```python
INSTALLED_APPS = [
    # ...
    "django_bs4",
]
```

The template tag library is called `bs4`, so templates load it with
`{% load bs4 %}`.

Bootstrap's CSS and JavaScript are loaded from the jsDelivr CDN by default.
See {doc}`settings` to point them somewhere else.
