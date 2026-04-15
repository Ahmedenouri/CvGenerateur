from django.db import models
from accounts.models import Admin

class CVTemplate(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    file_path = models.CharField(max_length=500)
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True, related_name='managed_templates')
