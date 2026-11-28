from django.db import models

class Repo(models.Model):
    name = models.CharField(max_length=200)
    owner_name = models.CharField(max_length=200)
    description = models.TextField()
    is_archived = models.BooleanField(default=False)
    last_check_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DatTimeField(auto_now_add=True)