# Settings

All settings are optional. Put the ones you want to change in a `BOOTSTRAP4`
dict in your `settings.py`; anything you leave out keeps its default. The
settings are read when a tag renders, so `override_settings` works in tests.

```python
BOOTSTRAP4 = {
    # The URL of jQuery, used when jQuery is included.
    "jquery_url": "https://code.jquery.com/jquery-3.7.1.min.js",
    # The base URL of the Bootstrap dist folder.
    "base_url": "https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/",
    # Full URL of the Bootstrap CSS (None means base_url + css/bootstrap.min.css).
    "css_url": None,
    # Full URL of an extra theme stylesheet (None means no theme).
    "theme_url": None,
    # Full URL of the Bootstrap JavaScript
    # (None means base_url + js/bootstrap.bundle.min.js).
    "javascript_url": None,
    # Put the JavaScript in <head> (only used by bs4/base.html).
    "javascript_in_head": False,
    # Include jQuery in {% bootstrap_javascript %}.
    "include_jquery": False,
    # Label and field classes for the horizontal layout.
    "horizontal_label_class": "col-md-3",
    "horizontal_field_class": "col-md-9",
    # Set the HTML required attribute on required fields.
    "set_required": True,
    # Set the HTML disabled attribute on every field.
    "set_disabled": False,
    # Use the label as placeholder when the widget has none.
    "set_placeholder": True,
    # Add is-valid to the inputs of a bound form that have no errors.
    "set_valid": False,
    # Extra classes on div.form-group for required, invalid and valid fields.
    # A form's own required_css_class / error_css_class win over these.
    "required_css_class": "",
    "error_css_class": "",
    "success_css_class": "",
    # CSS class of {% bootstrap_icon %}; {icon} is replaced with the name.
    "icon_class": "bi bi-{icon}",
    # Renderer classes, by layout.
    "formset_renderers": {
        "default": "django_bs4.renderers.FormsetRenderer",
    },
    "form_renderers": {
        "default": "django_bs4.renderers.FormRenderer",
    },
    "field_renderers": {
        "default": "django_bs4.renderers.FieldRenderer",
        "inline": "django_bs4.renderers.InlineFieldRenderer",
    },
}
```

`icon_class` defaults to [Bootstrap Icons](https://icons.getbootstrap.com/).
Bootstrap 4 doesn't ship an icon font, so load the one you use yourself, or
set `icon_class` to something like `"fa fa-{icon}"` for Font Awesome.
