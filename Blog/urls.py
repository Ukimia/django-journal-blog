from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from blogs import views


urlpatterns = [
    path("", views.home, name="home"),
    path("admin/", admin.site.urls),
    path("accounts/signup/", views.signup, name="signup"),
    path("accounts/login/", LoginView.as_view(
        template_name="form.html", extra_context={"heading": "登录", "action": "登录"}
    ), name="login"),
    path("accounts/logout/", LogoutView.as_view(), name="logout"),
    path("posts/new/", views.post_form, name="new"),
    path("posts/<int:pk>/edit/", views.post_form, name="edit"),
]
