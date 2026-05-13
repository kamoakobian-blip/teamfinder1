from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from projects.models import Project
from .models import Favorite


class FavoriteListView(LoginRequiredMixin, ListView):
    model = Favorite
    template_name = "favorites/favorite_list.html"
    context_object_name = "favorites"

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user).select_related("project")


def add_favorite(request, project_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=401)
    project = get_object_or_404(Project, id=project_id)
    favorite, created = Favorite.objects.get_or_create(
        user=request.user, project=project
    )
    return JsonResponse({"status": "added"})


def remove_favorite(request, project_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=401)
    Favorite.objects.filter(user=request.user, project_id=project_id).delete()
    return JsonResponse({"status": "removed"})
