from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    path("list/", views.UserListView.as_view(), name="list"),
    path("<int:pk>/", views.UserDetailView.as_view(), name="detail"),
    path("filter/<str:filter_type>/", views.UserFilterView.as_view(), name="filter"),
]
