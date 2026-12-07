from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .roles import assigned_role


class SignInForm(AuthenticationForm):
    username = forms.EmailField(
        label="Work email",
        max_length=254,
        widget=forms.EmailInput(attrs={"autocomplete": "username", "autocapitalize": "none"}),
    )
    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": "The work email or password is incorrect.",
    }

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if assigned_role(user) is None:
            raise self.get_invalid_login_error()


class HireForm(forms.Form):
    name = forms.CharField()
    work_email = forms.CharField(widget=forms.EmailInput())
    role = forms.CharField()
    team = forms.CharField()
    start_date = forms.CharField(widget=forms.DateInput(attrs={"type": "date"}))
