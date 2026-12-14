# Changelog

All notable changes to this project are documented here. The format is based
on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-13

### Breaking

- The Python package is now `django_bs4` instead of `bs4`, which clashed with
  BeautifulSoup. Add `"django_bs4"` to `INSTALLED_APPS` and use
  `django_bs4.renderers.*` paths in the renderer settings. Templates keep
  `{% load bs4 %}` and the `bs4/` template names.
- The rendered markup uses Bootstrap 4 classes instead of Bootstrap 3 ones:
  `is-invalid`/`is-valid` on inputs, `invalid-feedback` for errors,
  `form-text` for help text, `form-check` for checkboxes and radios,
  `input-group-prepend`/`input-group-append`, `form-control-sm`/`lg`,
  `col-form-label` and `row` in the horizontal layout, and `page-item`/
  `page-link` in pagination. CSS or JavaScript that targets the old classes
  needs updating.
- `error_css_class` and `success_css_class` default to `""`. Inputs with
  errors get `is-invalid`; the new `set_valid` setting adds `is-valid` to the
  other inputs of a bound form.
- `bootstrap_icon` renders Bootstrap Icons classes (`bi bi-<name>`) by
  default, set by the new `icon_class` setting. Bootstrap 4 has no
  glyphicons.
- Requires Python 3.12 or later and Django 5.2 or later.

### Added

- Python 3.13 and 3.14, Django 6.0 and 6.1 support.
- `icon_class` and `set_valid` settings.
- Documentation site built with Sphinx.
- GitHub Actions for tests, linting, type checks, pip-audit, CodeQL and
  releases to PyPI.

### Changed

- Default asset URLs use https, jQuery 3.7.1 and `bootstrap.bundle.min.js`,
  which includes Popper.
- `size="xs"` on buttons gives `btn-sm`; Bootstrap 4 dropped `btn-xs`.
- Packaging moved to `pyproject.toml` with hatchling and a `src/` layout.
  Tests are no longer shipped in the wheel.
- The demo project uses the template tags for every page.

### Fixed

- Leftovers of the unfinished `bootstrap3` rename broke imports and
  rendering (template tag library, template paths and renderer imports).
- `BOOTSTRAP4` settings were copied at import, so `override_settings` and
  later changes were ignored.
- The `set_required` and `set_disabled` settings were ignored, and
  `set_required=False` didn't remove `required` from MultiWidget fields.
- Importing the app failed unless `django.contrib.auth` was installed.
- `addon_before`/`addon_after` given in widget attrs were rendered as HTML
  attributes on the input and lost after the first render.
- The pagination window showed 12 pages on the first page and 7 on the last
  with `pages_to_show=11`. An empty page parameter in `url` was not removed.
- Checkbox labels were not escaped.
- `CheckboxSelectMultiple` options got the radio classes, and options were
  not styled with the `<div>` markup Django 4+ renders.

### Removed

- `setup.py`, `MANIFEST.in`, Travis CI, `runtests.py`, `requirements.txt`
  and the Python 2 compatibility code.

## [0.0.1] - 2016-03-18

- Initial version.

[Unreleased]: https://github.com/rangertaha/django-bs4/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/rangertaha/django-bs4/releases/tag/v0.1.0
