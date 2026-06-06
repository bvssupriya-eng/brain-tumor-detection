from django.urls import path
from . import views

urlpatterns = [
    path('',views.index, name='index'),

    path('signup/',views.signup, name='signup'),
    path('login/',views.login, name='login'),
    path('detection/',views.detection, name='detection'),
    path('upload/',views.upload, name='upload'),
]