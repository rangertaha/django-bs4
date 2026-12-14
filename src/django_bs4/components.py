from django.utils.safestring import mark_safe

from .bootstrap import get_bootstrap_setting
from .text import text_value
from .utils import render_tag


def render_icon(icon, title=""):
    """
    Render an icon using the ``icon_class`` setting (Bootstrap Icons by default)
    """
    attrs = {
        "class": get_bootstrap_setting("icon_class").format(icon=icon),
    }
    if title:
        attrs["title"] = title
    return render_tag("span", attrs=attrs)


def render_alert(content, alert_type=None, dismissable=True):
    """
    Render a Bootstrap alert
    """
    button = ""
    if not alert_type:
        alert_type = "info"
    css_classes = ["alert", "alert-" + text_value(alert_type)]
    if dismissable:
        css_classes += ["alert-dismissible", "fade", "show"]
        button = (
            '<button type="button" class="close" data-dismiss="alert" '
            'aria-label="Close"><span aria-hidden="true">&times;</span></button>'
        )
    button_placeholder = "__BUTTON__"
    return mark_safe(
        render_tag(
            "div",
            attrs={"class": " ".join(css_classes), "role": "alert"},
            content=text_value(content) + button_placeholder,
        ).replace(button_placeholder, button)
    )
