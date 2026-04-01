from django.db import models

# Create your models here.

from django.contrib.auth.models import User

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    ingredients = models.TextField()
    instructions = models.TextField()
    image = models.ImageField(upload_to='recipe/')
    cuisine = models.CharField(max_length=100)
    meal_type = models.CharField(max_length=100)


    def __str__(self):
        return self.name


class Review(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(
        choices=[
            (1, '1'),
            (2, '2'),
            (3, '3'),
            (4, '4'),
            (5, '5'),
        ]
    )

    comment = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.recipe.name}"
