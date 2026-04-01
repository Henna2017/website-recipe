from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username','email','password1','password2')

class LoginForm(forms.Form):
        username=forms.CharField(max_length=50)
        password=forms.CharField(widget=forms.PasswordInput)
from app1.models import Recipe
class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields='__all__'

from app1.models import Review
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields=['rating','comment']