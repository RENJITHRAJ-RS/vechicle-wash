from django.db import models

class Wash(models.Model):
    vehicle = models.CharField(max_length=10)
    rate = models.IntegerField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.vehicle