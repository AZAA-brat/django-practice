from django.urls import path
from .views import LoginView, RefreshView

urlpatterns = [
    path("token/", LoginView.as_view()),
    path("token/refresh/", RefreshView.as_view()),
]
