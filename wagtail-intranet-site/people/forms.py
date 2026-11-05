from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django import forms

from people.models import Person


class PersonSearchForm(forms.Form):
    q = forms.CharField(label="Search people", required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_action = "/people/"
        self.helper.form_method = "get"
        self.helper.add_input(Submit("", "Search"))


class PersonEditForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit("", "Save"))
