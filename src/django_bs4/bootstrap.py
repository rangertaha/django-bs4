from importlib import import_module

from django.conf import settings

# Default settings
BOOTSTRAP4_DEFAULTS = {
    "jquery_url": "https://code.jquery.com/jquery-3.7.1.min.js",
    "base_url": "https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/",
    "css_url": None,
    "theme_url": None,
    "javascript_url": None,
    "javascript_in_head": False,
    "include_jquery": False,
    "horizontal_label_class": "col-md-3",
    "horizontal_field_class": "col-md-9",
    "set_required": True,
    "set_disabled": False,
    "set_placeholder": True,
    "set_valid": False,
    "required_css_class": "",
    "error_css_class": "",
    "success_css_class": "",
    "icon_class": "bi bi-{icon}",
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


def get_bootstrap_setting(setting, default=None):
    """
    Read a setting from ``settings.BOOTSTRAP4``, falling back to the defaults
    """
    user_settings = getattr(settings, "BOOTSTRAP4", {})
    if setting in user_settings:
        return user_settings[setting]
    return BOOTSTRAP4_DEFAULTS.get(setting, default)


def bootstrap_url(postfix):
    """
    Prefix a relative url with the bootstrap base url
    """
    return get_bootstrap_setting("base_url") + postfix


def jquery_url():
    """
    Return the full url to jQuery file to use
    """
    return get_bootstrap_setting("jquery_url")


def javascript_url():
    """
    Return the full url to the Bootstrap JavaScript file
    """
    return get_bootstrap_setting("javascript_url") or bootstrap_url(
        "js/bootstrap.bundle.min.js"
    )


def css_url():
    """
    Return the full url to the Bootstrap CSS file
    """
    return get_bootstrap_setting("css_url") or bootstrap_url("css/bootstrap.min.css")


def theme_url():
    """
    Return the full url to the theme CSS file
    """
    return get_bootstrap_setting("theme_url")


def get_renderer(renderers, **kwargs):
    layout = kwargs.get("layout", "")
    path = renderers.get(layout, renderers["default"])
    mod, cls = path.rsplit(".", 1)
    return getattr(import_module(mod), cls)


def get_formset_renderer(**kwargs):
    renderers = get_bootstrap_setting("formset_renderers")
    return get_renderer(renderers, **kwargs)


def get_form_renderer(**kwargs):
    renderers = get_bootstrap_setting("form_renderers")
    return get_renderer(renderers, **kwargs)


def get_field_renderer(**kwargs):
    renderers = get_bootstrap_setting("field_renderers")
    return get_renderer(renderers, **kwargs)
