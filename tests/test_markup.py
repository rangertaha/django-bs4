import pytest
from bs4 import BeautifulSoup
from django import forms
from django.template import engines
from django.test import override_settings


class ContactForm(forms.Form):
    name = forms.CharField(help_text="Your full name")
    email = forms.EmailField()
    agree = forms.BooleanField(required=False, label="I agree")
    color = forms.ChoiceField(
        choices=[("r", "Red"), ("g", "Green")],
        widget=forms.RadioSelect(attrs={"class": "colors"}),
    )


def render(text, **context):
    html = engines["django"].from_string("{% load bs4 %}" + text).render(context)
    return BeautifulSoup(html, "html.parser")


def classes(tag):
    return tag.get("class", [])


def test_unbound_field_has_no_validation_class():
    soup = render("{% bootstrap_field form.name %}", form=ContactForm())
    field = soup.find("input", attrs={"name": "name"})
    assert classes(field) == ["form-control"]
    assert soup.find(class_="invalid-feedback") is None


def test_invalid_field():
    form = ContactForm({"name": "", "email": "nope"})
    soup = render("{% bootstrap_field form.email %}", form=form)
    field = soup.find("input", attrs={"name": "email"})
    assert "is-invalid" in classes(field)
    feedback = soup.find(class_="invalid-feedback")
    assert "d-block" in classes(feedback)
    assert "valid email" in feedback.text


def test_valid_field_in_bound_form():
    form = ContactForm({"name": "Ann", "email": "nope"})
    soup = render("{% bootstrap_field form.name %}", form=form)
    assert classes(soup.find("input")) == ["form-control"]
    with override_settings(BOOTSTRAP4={"set_valid": True}):
        soup = render("{% bootstrap_field form.name %}", form=form)
    assert classes(soup.find("input")) == ["form-control", "is-valid"]


def test_help_text_uses_form_text():
    soup = render("{% bootstrap_field form.name %}", form=ContactForm())
    help_text = soup.find("small")
    assert classes(help_text) == ["form-text", "text-muted"]
    assert help_text.text == "Your full name"


def test_checkbox_uses_form_check():
    soup = render("{% bootstrap_field form.agree %}", form=ContactForm())
    wrapper = soup.find("div", class_="form-check")
    field = wrapper.find("input")
    label = wrapper.find("label")
    assert classes(field) == ["form-check-input"]
    assert classes(label) == ["form-check-label"]
    assert label["for"] == field["id"]
    assert label.text == "I agree"


def test_checkbox_label_is_escaped():
    class Form(forms.Form):
        accept = forms.BooleanField(label="<b>Accept</b>")

    soup = render("{% bootstrap_field form.accept %}", form=Form())
    assert soup.find("b") is None
    assert soup.find("label").text == "<b>Accept</b>"


def test_radio_label_follows_input():
    soup = render("{% bootstrap_field form.color %}", form=ContactForm({}))
    for option in soup.find_all("div", class_="form-check"):
        field, label = option.find_all(recursive=False)
        assert field.name == "input"
        assert "is-invalid" in classes(field)
        assert label.name == "label"
        assert label["for"] == field["id"]
    assert [label.text for label in soup.select(".form-check-label")] == [
        "Red",
        "Green",
    ]


def test_radio_select_keeps_custom_class_on_wrapper():
    soup = render("{% bootstrap_field form.color %}", form=ContactForm())
    wrapper = soup.find(id="id_color")
    assert classes(wrapper) == ["colors"]
    for option in wrapper.find_all("input"):
        assert classes(option) == ["form-check-input", "colors"]


def test_horizontal_layout():
    soup = render(
        '{% bootstrap_field form.name layout="horizontal" %}', form=ContactForm()
    )
    group = soup.find("div", class_="form-group")
    assert "row" in classes(group)
    assert classes(group.find("label")) == ["col-form-label", "col-md-3"]
    assert group.find("div", class_="col-md-9").find("input") is not None


def test_horizontal_checkbox_gets_spacer_label():
    soup = render(
        '{% bootstrap_field form.agree layout="horizontal" %}', form=ContactForm()
    )
    spacer = soup.find("label", class_="col-form-label")
    assert spacer.text == "\xa0"


def test_hidden_label():
    soup = render(
        "{% bootstrap_field form.name show_label=False %}", form=ContactForm()
    )
    assert "sr-only" in classes(soup.find("label"))


def test_input_group_size():
    soup = render(
        '{% bootstrap_field form.name addon_before="@" size="lg" %}', form=ContactForm()
    )
    group = soup.find("div", class_="input-group")
    assert classes(group) == ["input-group", "input-group-lg"]


def test_buttons_horizontal_layout():
    soup = render('{% buttons submit="Send" layout="horizontal" %}{% endbuttons %}')
    group = soup.find("div")
    assert classes(group) == ["form-group", "row"]
    assert classes(group.find("label")) == ["col-form-label", "col-md-3"]
    assert group.find("button")["type"] == "submit"


def test_form_errors_alert():
    class Form(forms.Form):
        def clean(self):
            raise forms.ValidationError("Broken")

    form = Form({})
    form.is_valid()
    soup = render("{% bootstrap_form_errors form %}", form=form)
    alert = soup.find("div", class_="alert")
    assert classes(alert) == [
        "alert",
        "alert-danger",
        "alert-dismissible",
        "fade",
        "show",
    ]
    assert alert.find("button", class_="close")["data-dismiss"] == "alert"


@pytest.mark.parametrize(
    ("number", "first_disabled", "last_disabled"),
    [(1, True, False), (5, False, False), (10, False, True)],
)
def test_pagination_markup(number, first_disabled, last_disabled):
    from django.core.paginator import Paginator

    page = Paginator(range(100), 10).page(number)
    soup = render("{% bootstrap_pagination page %}", page=page)
    items = soup.find("ul", class_="pagination").find_all("li")
    assert all("page-item" in classes(item) for item in items)
    assert ("disabled" in classes(items[0])) is first_disabled
    assert ("disabled" in classes(items[-1])) is last_disabled
    active = soup.find("li", class_="active")
    assert active.text.strip() == str(number)


class AddonForm(forms.Form):
    price = forms.CharField(
        widget=forms.TextInput(attrs={"addon_before": "$", "addon_after": ".00"})
    )
    when = forms.SplitDateTimeField()


def test_addon_attrs_are_not_rendered_as_html_attributes():
    soup = render("{% bootstrap_field form.price %}", form=AddonForm())
    field = soup.find("input")
    assert "addon_before" not in field.attrs
    assert "addon_after" not in field.attrs


def test_rendering_a_field_twice_gives_the_same_markup():
    form = AddonForm()
    first = render("{% bootstrap_field form.price %}", form=form)
    second = render("{% bootstrap_field form.price %}", form=form)
    assert first == second
    assert second.find("div", class_="input-group-prepend") is not None
    render('{% bootstrap_field form.when size="sm" %}', form=form)
    soup = render("{% bootstrap_field form.when %}", form=form)
    for field in soup.find_all("input"):
        assert "form-control-sm" not in classes(field)


def test_set_required_false_on_multiwidget():
    form = AddonForm()
    soup = render("{% bootstrap_field form.when set_required=False %}", form=form)
    assert all("required" not in field.attrs for field in soup.find_all("input"))
    soup = render("{% bootstrap_field form.when %}", form=form)
    assert all("required" in field.attrs for field in soup.find_all("input"))
