from django.urls import path
from . import views

app_name = "favorites"

urlpatterns = [
    path("", views.FavoriteListView.as_view(), name="list"),
    path("add/<int:project_id>/", views.add_favorite, name="add"),
    path("remove/<int:project_id>/", views.remove_favorite, name="remove"),
]
