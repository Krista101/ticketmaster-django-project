from django.db import models

# Create your models here.
class Favorites(models.Model):
    event_id = models.CharField(max_length=200, unique=True)
    event_name = models.CharField(max_length=200)
    venue_name = models.CharField(max_length=200, blank=True)
    event_date = models.CharField(max_length=100, blank=True)
    event_url = models.URLField(max_length=200, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.event_name