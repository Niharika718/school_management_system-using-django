from django.contrib import admin
from app1.models import stu_data,tea_data

# Register your models here.
class stu_admin(admin.ModelAdmin):
    list_display=['stu_id','stu_name','stu_mbl','stu_email','stu_class','stu_pic','stu_cer']
    ordering=['stu_id']
    list_filter=['stu_class']
    list_editable=['stu_name']
admin.site.register(stu_data,stu_admin)   


class tea_admin(admin.ModelAdmin):
    list_display=['tea_id','tea_name','tea_mbl','tea_email','tea_age','tea_pic','tea_cer']
    ordering=['tea_id']
    list_filter=['tea_age']
    list_editable=['tea_name']
admin.site.register(tea_data,tea_admin)   