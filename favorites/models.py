from django.db import models
from django.conf import settings
from projects.models import Project


class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorites"
    )
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="favorited_by"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "project")
        verbose_name = "Избранное"
        verbose_name_plural = "Избранные проекты"

    def __str__(self):
        return f"{self.user} -> {self.project}"
