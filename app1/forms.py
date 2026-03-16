from django import forms
from app1.models import stu_data,tea_data

class stu_form(forms.ModelForm):
    class Meta:
        model=stu_data
        fields='__all__'

class tea_form(forms.ModelForm):
    class Meta:
        model = tea_data
        fields = '__all__'        