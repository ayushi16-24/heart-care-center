from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("gallery/", views.gallery, name="gallery"),
    path("enquiry/", views.submit_enquiry, name="submit_enquiry"),
    path("doctors/<int:pk>/", views.doctor_detail, name="doctor_detail"),
    path("departments/<int:pk>/", views.department_detail, name="department_detail"),
]
