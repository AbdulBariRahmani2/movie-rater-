from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator


class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def no_of_ratings(self):
        return self.ratings.count()

    def avg_rating(self):
        ratings = self.ratings.all()

        if ratings.exists():
            total = sum(rating.stars for rating in ratings)
            return total / ratings.count()

        return 0

    def __str__(self):
        return self.title


class Rating(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='ratings'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='ratings'
    )

    stars = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'movie'],
                name='unique_user_movie_rating'
            )
        ]

    def __str__(self):
        return f"{self.movie.title} - {self.stars} stars"