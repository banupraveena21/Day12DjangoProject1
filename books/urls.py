from django.urls import path
from . import views

urlpatterns = [
    path('', views.contact_list, name='contact_list'),
    path('home/', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('new/', views.contact_create, name='contact_create'),
    path('feedback/', views.feedback_view, name='feedback'),
]
