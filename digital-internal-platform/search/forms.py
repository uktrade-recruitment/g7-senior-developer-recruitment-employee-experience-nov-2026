from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django import forms
from django.urls import reverse


class SearchForm(forms.Form):
    query = forms.CharField(label="Search term", max_length=200, required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_action = reverse("search")
        self.helper.form_method = "get"
        self.helper.add_input(Submit("", "Search"))
