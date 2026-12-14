from django.contrib import admin
from .models import Genre, MoviePerson, Movie, MovieReview
# Register your models here.



@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'release_date', 'rating', 'duration', 'budget', 'poster')


@admin.register(MovieReview)
class MovieReviewAdmin(admin.ModelAdmin):
    list_display = ('author', 'movie', 'text', 'likes', 'created_at') 


@admin.register(MoviePerson)
class MoviePerson(admin.ModelAdmin):
    list_display = ('name', 'birthday', 'photo', 'role')

