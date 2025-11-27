from django.db import models

# Create your models here.


class Phone(models.Model):
    model = models.CharField(max_length=120)
    description = models.CharField(max_length=120)
    stock = models.IntegerField()
    category = models.CharField(max_length=50)
    price = models.IntegerField()
    created_at= models.IntegerField()

    def __str__(self):
        return self.model
