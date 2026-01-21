from .import views
from django.urls import path


app_name = "agroapp"


urlpatterns = [
    path('', views.home, name="home"),
]