"""
URL configuration for workshop project.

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
from django.urls import include, path
from accountapp.views import home, ListDoctors
from rest_framework.routers import DefaultRouter

from accountapp.views_api import doctorViewSet, specialtyViewSet


router = DefaultRouter()
router.register(r'doctors', doctorViewSet) 
router.register(r'specialities', specialtyViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('Template/', ListDoctors, name='doctors-template'),
    path('admin/', admin.site.urls),
    path('account/', include('accountapp.urls')),
    path('api/', include(router.urls)),
]
