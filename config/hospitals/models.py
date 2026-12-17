from django.db import models
class Hospital(models.Model):
    name=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    address=models.CharField(max_length=200, default="Anantapur", blank=True)
    def __str__(self):
        return self.name
