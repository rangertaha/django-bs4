import subprocess
import sys
import textwrap


def test_works_without_auth_and_admin_apps():
    # django.contrib.auth.forms can only be imported with the auth app installed.
    script = textwrap.dedent(
        """
        import django
        from django.conf import settings

        settings.configure(
            INSTALLED_APPS=["django_bs4"],
            TEMPLATES=[
                {
                    "BACKEND": "django.template.backends.django.DjangoTemplates",
                    "APP_DIRS": True,
                }
            ],
        )
        django.setup()

        from django import forms
        from django.template import engines

        class Form(forms.Form):
            name = forms.CharField()
            upload = forms.FileField()

        template = engines["django"].from_string("{% load bs4 %}{% bootstrap_form form %}")
        print(template.render({"form": Form()}))
        """
    )
    result = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    assert 'class="form-control"' in result.stdout
    assert 'class="form-control-file"' in result.stdout
