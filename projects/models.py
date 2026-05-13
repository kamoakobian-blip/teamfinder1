from django.db import models
from django.conf import settings


class Project(models.Model):
    STATUS_CHOICES = [
        ("active", "Активен"),
        ("completed", "Завершён"),
        ("frozen", "Заморожен"),
    ]

    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="projects"
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name="participating_projects", blank=True
    )

    def __str__(self):
        return self.title
