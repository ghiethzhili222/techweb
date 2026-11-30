from django.urls import path
from .views import home, detail_doctor, listDoctorsView, adddoctorview

urlpatterns = [    path('home/<str:name>/', home, name='homePage'),
    path('doctors/', listDoctorsView.as_view(), name='listDoctors'),
    path('doctors/<int:id>/', detail_doctor, name='detailDoctor'),
    path('doctors/list/', listDoctorsView.as_view(), name='listDoctorsView'),
    path('doctors/add/', adddoctorview.as_view(), name='adddoctor'),
]