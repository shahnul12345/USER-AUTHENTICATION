from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, Book

class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["email", "password1", "password2"]

class LoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email")

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "published_date", "description"]
        widgets = {
            "published_date": forms.DateInput(
                attrs={"type": "date"}
            )
        }
