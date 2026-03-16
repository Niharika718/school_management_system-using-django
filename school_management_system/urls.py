"""
URL configuration for school_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1.views import stu_rec,tea_rec,new_stu
from django.conf import settings
from django.conf.urls.static import static
from app1.views import update_stu,delete_stu
from app1.views import new_tea,update_tea,delete_tea
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',stu_rec,name='stu_details'),
    path('teacher/',tea_rec,name='tea_details'),

    path('stu_form/',new_stu,name='stud_form'),
    path('tea_form/',new_tea,name='teach_form'),

    path('stu_update<int:id>/',update_stu,name='stu_update'),
    path('stu_delete<int:id>/',delete_stu,name='delete_stu'),

    path('tea_update<int:id>/',update_tea,name='tea_update'),
    path('tea_delete<int:id>/',delete_tea,name='delete_tea')
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
