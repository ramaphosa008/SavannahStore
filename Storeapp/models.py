from django.db import models

# Create your models here.
class Product(models.Model):
    ProductName = models.CharField()
    Quantity = models.IntegerField()
    Price = models.IntegerField()
    Description = models.TextField()
