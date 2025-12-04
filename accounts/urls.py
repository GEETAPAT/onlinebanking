from django.urls import path
#from .views import register, login_view
#from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    #path("logout/", views.LogoutView.as_view(), name="logout"),   
]
