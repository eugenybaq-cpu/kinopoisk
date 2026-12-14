from django.db import models
from accounts.models import User
# Create your models here.
class MoviePerson(models.Model):
    class RoleType(models.TextChoices):
        ACTOR = 'actor', 'Actor'
        DIRECTOR = 'director', 'Director'

    name = models.CharField(max_length=255)
    birthday = models.DateField(blank=True, null=True)    
    photo = models.ImageField(upload_to='kinopoisk/images/person/photos/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=RoleType.choices, blank=True, null=True)

    def __str__(self):
        return self.name

class Genre(models.Model):
    name = models.CharField(max_length=40, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=110)
    description = models.TextField(blank=True, null=True)
    release_date = models.DateField(blank=True, null=True)
    rating = models.CharField(blank=True, null=True)
    duration = models.PositiveSmallIntegerField()
    budget = models.PositiveIntegerField()
    genres = models.ManyToManyField(Genre, related_name='movies')
    actors = models.ManyToManyField(MoviePerson, related_name='acted_in_movies')
    directors = models.ManyToManyField(MoviePerson, related_name='directed_movies')
    poster = models.ImageField(upload_to='Kinopoisk/images/movies/posters/', blank=True, null=True) 

    def __str__(self):
        return self.title

class MovieReview(models.Model):
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='reviews')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    text = models.TextField(blank=True, null=True)
    likes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return f"Отзыв на {self.movie.title}"
