from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("anonima/", views.sesion_anonima, name="anonima"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="login.html"),
        name="login",
    ),
    path("protegida/", views.protegida, name="protegida"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
