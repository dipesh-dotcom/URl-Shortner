from django.db import models
from django.utils import timezone

class Url(models.Model):    
    shortId = models.CharField(unique=True, max_length=10, editable=False)
    redirectURL = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.shortId
 
class Visit(models.Model):
    short_url = models.ForeignKey(Url, on_delete=models.CASCADE, related_name="visits")
    visitedHistory = models.DateTimeField(default=timezone.now)
