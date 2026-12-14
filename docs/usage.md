# Usage

Load the `bs4` library in a template and use its tags. This page loads the
Bootstrap CSS and JavaScript, shows any messages and renders a form:

```django
{% load bs4 %}
<!DOCTYPE html>
<html>
<head>
    {% bootstrap_css %}
</head>
<body>
    {% bootstrap_messages %}

    <form method="post">
        {% csrf_token %}
        {% bootstrap_form form %}
        {% buttons submit="Save" %}{% endbuttons %}
    </form>

    {% bootstrap_javascript jquery=True %}
</body>
</html>
```

Bootstrap 4's JavaScript needs jQuery. Pass `jquery=True` or set
`include_jquery` in {doc}`settings` if your page doesn't load it already.

## Layouts

`bootstrap_form`, `bootstrap_formset` and `bootstrap_field` take a `layout`
argument. The default stacks labels above the inputs.

`layout="horizontal"` puts the label and input side by side. The label gets
`col-form-label` plus `horizontal_label_class` (`col-md-3` by default), the
input is wrapped in `horizontal_field_class` (`col-md-9`) and the
`form-group` gets `row`:

```django
{% bootstrap_form form layout="horizontal" %}
{% buttons submit="Save" layout="horizontal" %}{% endbuttons %}
```

`layout="inline"` hides the labels (`sr-only`) and help text and moves the
error messages into the input's `title`. Put `form-inline` on the `<form>`:

```django
<form method="post" class="form-inline">
    {% csrf_token %}
    {% bootstrap_form form layout="inline" %}
</form>
```

## Fields

Render fields one at a time with `bootstrap_field`:

```django
{% bootstrap_field form.email %}
{% bootstrap_field form.price addon_before="$" addon_after=".00" %}
{% bootstrap_field form.subject size="sm" show_help=False %}
```

Inputs with errors get `is-invalid` and the messages are shown in an
`invalid-feedback` block. Set `set_valid` to also mark the inputs of a bound
form that have no errors with `is-valid`. Help text is rendered in `small.form-text`.

Input group addons can also be set on the widget:

```python
price = forms.DecimalField(
    widget=forms.TextInput(attrs={"addon_before": "$", "addon_after": ".00"})
)
```

## Demo project

The `demo/` folder has a small project that shows a form in each layout,
messages, pagination and an alert. From a checkout:

```bash
uv run python demo/manage.py runserver
```
