from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from .models import User
from projects.models import Project
from favorites.models import Favorite


class UserListView(ListView):
    model = User
    template_name = "users/user_list.html"
    context_object_name = "users"
    paginate_by = 12
    ordering = ["-date_joined"]


class UserDetailView(DetailView):
    model = User
    template_name = "users/user_detail.html"


class UserFilterView(LoginRequiredMixin, ListView):
    model = User
    template_name = "users/user_list.html"
    context_object_name = "users"
    paginate_by = 12

    def get_queryset(self):
        filter_type = self.kwargs.get("filter_type")
        user = self.request.user

        if filter_type == "favorite_authors":
            # Авторы избранных проектов пользователя
            favorite_projects = Favorite.objects.filter(user=user).values_list(
                "project", flat=True
            )
            return User.objects.filter(projects__in=favorite_projects).distinct()

        elif filter_type == "participating_authors":
            # Авторы проектов, в которых участвует пользователь
            participating_projects = user.participating_projects.all()
            return (
                User.objects.filter(projects__in=participating_projects)
                .exclude(id=user.id)
                .distinct()
            )

        elif filter_type == "my_fans":
            # Пользователи, которым нравятся проекты текущего пользователя
            my_projects = Project.objects.filter(author=user)
            return (
                User.objects.filter(favorites__project__in=my_projects)
                .exclude(id=user.id)
                .distinct()
            )

        elif filter_type == "my_participants":
            # Участники проектов текущего пользователя
            my_projects = Project.objects.filter(author=user)
            return (
                User.objects.filter(participating_projects__in=my_projects)
                .exclude(id=user.id)
                .distinct()
            )

        return User.objects.all()
