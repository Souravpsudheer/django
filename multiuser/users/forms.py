from django import forms
from users.models import CustomUser
from django.contrib.auth.forms import UserCreationForm




class SignupForm(UserCreationForm):
    role_choices=[('student','Student'),('teacher','Teacher')]
    role=forms.ChoiceField(choices=role_choices)


    class Meta:
            model=CustomUser
            fields=['username','password1','password2','first_name','last_name','email','phone','role']


class LoginForm(forms.Form):
    username=