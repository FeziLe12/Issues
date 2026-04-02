from django.db import models

# Create your models here.

from django.db import models

class Issue(models.Model):
    issue_type = models.CharField(max_length=100)
    sub_issue = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=255)
    description = models.TextField()
    phone = models.CharField(max_length=10)
    status = models.CharField(max_length=50, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='issue_images/', blank=True, null=True)

    def __str__(self):
        return self.issue_type
