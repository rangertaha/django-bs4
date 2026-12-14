from django import forms

COLOR_CHOICES = [("blue", "Blue"), ("green", "Green"), ("black", "Black")]


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField(help_text="We'll never share your email.")
    password = forms.CharField(widget=forms.PasswordInput)
    price = forms.DecimalField(
        widget=forms.TextInput(attrs={"addon_before": "$", "addon_after": ".00"})
    )
    birthday = forms.DateField(
        required=False,
        widget=forms.SelectDateWidget(years=range(1980, 2011)),
    )
    color = forms.ChoiceField(choices=COLOR_CHOICES, widget=forms.RadioSelect)
    colors = forms.MultipleChoiceField(
        required=False, choices=COLOR_CHOICES, widget=forms.CheckboxSelectMultiple
    )
    message = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}))
    attachment = forms.FileField(required=False)
    subscribe = forms.BooleanField(required=False, label="Send me updates")
