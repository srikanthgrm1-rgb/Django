"""
URL configuration for LMS_Project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app.views import *
from django.conf.urls.static import static
from LMS_Project import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('std_dashboard',std_dashboard,name='std_dashboard'),
    path('std_profile',std_profile,name='std_profile'),
    path('course_details',course_details,name='course_details'),
    path('add_student',add_student,name='add_student'),
    path('course_allocation',course_allocation,name='course_allocation'),
    path('video_allocation',video_allocation,name='video_allocation'),
    path('std_details',std_details,name='std_details'),
    path('admin_login',admin_login,name='admin_login'),
    path('std_login',std_login,name='std_login'),
    path('admin_logout',admin_logout,name='admin_logout'),
    path('std_logout',std_logout,name='std_logout'),
]

urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT    )
