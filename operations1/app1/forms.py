from django import forms
class AdditionForm(forms.Form):
    num1=forms.IntegerField()
    num2=forms.IntegerField()



class BmiForm(forms.Form):
    weight=forms.IntegerField()
    height=forms.IntegerField()



class SignupForm(forms.Form):
    username=forms.CharField()
    password=forms.CharField()
    email=forms.EmailField()

    gender_choices=[('male','Male'),('female','Female')]
    gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)

    role_choices=[('student','Student'),('admin','Admin')]
    role=forms.ChoiceField(choices=role_choices)


class CalorieForm(forms.Form):
    gender_choices=[('male','Male'),('female','Female')]
    gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)

    weight=forms.IntegerField()
    height=forms.IntegerField()
    age=forms.IntegerField()

    activity_choices=[('','Activity choice'),
                     ('1.2','sedentary'),
                      ('1.375','light'),
                      ('1.725','hard'),
                      ('1.9','very hard')]


    activity=forms.ChoiceField(choices=activity_choices)
