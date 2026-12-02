
from django.contrib import admin
from django.urls import path

from app import views


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path(
        "font-times/",
        views.font_times_view,
        name="font_times",
    ),
    path(
        "no-teen-sum/",
        views.no_teen_sum_view,
        name="no_teen_sum",
    ),
    path(
        "xyz-there/",
        views.xyz_there_view,
        name="xyz_there",
    ),
    path(
        "centered-average/",
        views.centered_average_view,
        name="centered_average",
    ),
]
