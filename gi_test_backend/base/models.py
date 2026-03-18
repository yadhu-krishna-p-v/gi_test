from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(120)
        ]
    )

    def __str__(self):
        return self.name