from django.conf import settings

if not settings.configured:
    settings.configure(
        SECRET_KEY="verification-only",
        INSTALLED_APPS=[],
        USE_I18N=False,
    )

import django
django.setup()

from django import forms


class SampleForm(forms.Form):
    choices = forms.MultipleChoiceField(
        choices=[
            ("a", "Option A"),
            ("b", "Option B"),
        ],
        widget=forms.CheckboxSelectMultiple,
    )


form = SampleForm(auto_id="custom_%s")
widgets = list(form["choices"].subwidgets)

assert len(widgets) == 2

for widget in widgets:
    actual = widget.id_for_label
    expected = widget.data["attrs"]["id"]

    print(
        f"INDEX={widget.data['index']} "
        f"EXPECTED={expected} "
        f"ACTUAL={actual} "
        f"PASS={actual == expected}"
    )

    assert actual == expected, (
        f"Label ID mismatch: {actual} != {expected}"
    )

print("ALL TESTS PASSED")
