from django.db import models

class Attraction(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    visit_time = models.IntegerField(help_text="Visit time in minutes")
    category = models.CharField(max_length=100)

class VirtualTour(models.Model):
    title = models.CharField(max_length=200)
    url = models.URLField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
