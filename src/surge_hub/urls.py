from django.urls import path

from access import views


urlpatterns = [
    path("login", views.SignInView.as_view(), name="login"),
    path("logout", views.SignOutView.as_view(), name="logout"),
    path("hub", views.hub, name="hub"),
    path("hub/hires/new", views.hire_form, name="hire_form"),
    path("api/hires", views.submit_hire, name="submit_hire"),
]
