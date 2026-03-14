from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    review = models.TextField()

    rating = models.IntegerField(
        validators=[MinValueValidator(1),MaxValueValidator(5)],
        default=3
        )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
# Create your models here.
