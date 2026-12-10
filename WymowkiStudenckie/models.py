from django.db import models
from django.contrib.auth.models import User

class Wymowka(models.Model):
    Tresc = models.CharField(max_length=200)
    Ocena = models.FloatField()
    IloscOcen = models.IntegerField()
    Autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.Tresc