from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

admin.site.site_header = "Polls administration"
admin.site.site_title = "Polls site admin"

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="polls:index"), name="home"),
    path("admin/", admin.site.urls),
    path("polls/", include("polls.urls")),
]
