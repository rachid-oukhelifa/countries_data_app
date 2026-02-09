from django.db import models

class Country(models.Model):
    cca3 = models.CharField(max_length=3, primary_key=True)
    cca2 = models.CharField(max_length=2)
    name = models.CharField(max_length=255)
    capital = models.CharField(max_length=255, blank=True)
    region = models.CharField(max_length=100, blank=True)
    subregion = models.CharField(max_length=100, blank=True)
    population = models.BigIntegerField()
    area = models.FloatField(null=True)
    flag = models.URLField(blank=True)
    currencies = models.JSONField(null=True)
    
    def __str__(self):
        return self.name