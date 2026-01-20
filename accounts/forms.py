from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django import forms
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ("username", "email", "age", "phone_number", )

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ("username", "email", "age", "phone_number", )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # optional: nicer widgets
        self.fields["age"].widget = forms.NumberInput(attrs={"min": 1, "max": 120})
        self.fields["phone_number"].widget = forms.TextInput(attrs={"placeholder": "+639XXXXXXXXX"})
