from django.db import models

class Traiteur(models.Model):
    nomcomplet = models.CharField(max_length=250)
    specialites = models.TextField()
    description = models.TextField()
    adresse = models.CharField(max_length=250)
    est_actif = models.BooleanField()
    email = models.EmailField()
    date_de_creation = models.DateTimeField()
    telephone = models.CharField(max_length=25)
    image = models.ImageField(upload_to='images/', blank=True, null=True)

