# django-bs4

[![CI](https://github.com/rangertaha/django-bs4/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/django-bs4/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/django-bs4/coverage.json)](https://github.com/rangertaha/django-bs4/actions/workflows/pages.yml)
[![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-blue)](https://github.com/rangertaha/django-bs4/blob/master/pyproject.toml)
[![Django](https://img.shields.io/badge/django-5.2%20%7C%206.0%20%7C%206.1-blue)](https://github.com/rangertaha/django-bs4/blob/master/pyproject.toml)
[![Docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://rangertaha.github.io/django-bs4/)
[![License](https://img.shields.io/github/license/rangertaha/django-bs4)](https://github.com/rangertaha/django-bs4/blob/master/LICENSE)

A Django app that renders forms, formsets, fields, buttons, alerts, messages
and pagination as [Bootstrap 4](https://getbootstrap.com/docs/4.6/) markup.
Forms are written as usual and rendered with the `bs4` template tag
library.

* Default, horizontal and inline form layouts
* Validation state with `is-invalid` and `invalid-feedback`
* Input group addons, checkbox and radio `form-check` markup, field sizes
* Bootstrap CSS and JavaScript from a CDN, or from your own URLs

## Requirements

* Python 3.12+
* [Django](https://www.djangoproject.com/) 5.2 or later

## Installation

```bash
pip install git+https://github.com/rangertaha/django-bs4
```

Add `django_bs4` to `INSTALLED_APPS` in your `settings.py`:

```python
INSTALLED_APPS = [
    # ...
    "django_bs4",
]
```

## Usage

Load the `bs4` tag library in a template and render a form:

```django
{% load bs4 %}

{% bootstrap_css %}

<form method="post">
    {% csrf_token %}
    {% bootstrap_form form %}
    {% buttons submit="Save" %}{% endbuttons %}
</form>

{% bootstrap_javascript jquery=True %}
```

Use `layout="horizontal"` or `layout="inline"` for the other form layouts,
and `bootstrap_field` to render one field at a time:

```django
{% bootstrap_form form layout="horizontal" %}
{% bootstrap_field form.price addon_before="$" addon_after=".00" %}
```

Other tags:

* `{% bootstrap_formset formset %}` renders a formset
* `{% bootstrap_button "Save" button_type="submit" %}` renders a button
* `{% bootstrap_alert "Saved" alert_type="success" %}` renders a dismissible alert
* `{% bootstrap_messages %}` renders `django.contrib.messages`
* `{% bootstrap_pagination page %}` renders a paginator page

## Configuration

All settings are optional and go in a `BOOTSTRAP4` dict in `settings.py`:

```python
BOOTSTRAP4 = {
    "base_url": "https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/",
    "include_jquery": True,
    "horizontal_label_class": "col-md-3",
    "horizontal_field_class": "col-md-9",
    "required_css_class": "required",
}
```

See the [docs](https://rangertaha.github.io/django-bs4/settings.html) for
every setting.

## Demo

The `demo/` folder has a small project with a form in each layout. From a
checkout, with [uv](https://docs.astral.sh/uv/):

```bash
uv run python demo/manage.py runserver
```

## Development

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
uv run mypy
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full list of checks.

## License

MIT, see [LICENSE](LICENSE).
