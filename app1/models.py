from django.db import models
from django.core.validators import RegexValidator

# Create your models here.
class stu_data(models.Model):
    stu_id=models.IntegerField(unique=True)
    stu_name=models.CharField(max_length=50)
        
    mbl=RegexValidator(r'[6-9][0-9]{9}',message='mbl no starts from 6 and have 10 digits')
    stu_mbl=models.CharField(max_length=10,validators=[mbl])
    stu_email=models.EmailField(unique=True)
    stu_class=models.IntegerField()
    stu_pic=models.ImageField(upload_to='images/',null=True,blank=True)
    stu_cer=models.FileField(upload_to='files/',null=True,blank=True)

class tea_data(models.Model):
    tea_id=models.IntegerField(unique=True)
    tea_name=models.CharField(max_length=50)
    
    mbl=RegexValidator(r'[6-9][0-9]{9}',message='mbl no starts from 6 and have 10 digits')
    tea_mbl=models.CharField(max_length=10,validators=[mbl])
    tea_email=models.EmailField(unique=True)
    tea_age=models.IntegerField()
    tea_pic=models.ImageField(upload_to='images/',null=True,blank=True)
    tea_cer=models.FileField(upload_to='files/',null=True,blank=True)    
