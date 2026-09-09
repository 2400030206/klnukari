from django.urls import path
from . import views

urlpatterns = [
    path('', views.jobseekerproject, name='jobseeker_home'),
    path('addprofile', views.addprofile, name='addprofile'),
    path('profilelist', views.profilelist, name='profilelist'),

]
