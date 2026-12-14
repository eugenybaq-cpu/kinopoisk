from django.shortcuts import render
from .models import Movie, MoviePerson, Genre
# Create your views here.

def actor_list(request):
    actors = MoviePerson.objects.filter(role=MoviePerson.RoleType.ACTOR)
    return render(request, 'person_list.html', {'person': actors})

def director_list(request):
    directors = MoviePerson.objects.filter(role=MoviePerson.RoleType.DIRECTOR)
    return render(request, 'person_list.html', {'person': directors})

def genre_list(request):
    genre = Genre.objects.all()
    return render(request, 'genre_list.html', {'genres': genre})

def movie_list(request):
    movie = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies':movie})

def movie_detail(request, movie_id):
    movies = Movie.objects.get(id = movie_id)
    return render(request, 'movie_detail.html', {'movie': movies})

def actor_detail(request, actor_id):
    actor = MoviePerson.objects.get(id=actor_id)
    return render(request, 'person_detail.html', {'persons': actor})

def director_detail(request, director_id):
    director = MoviePerson.objects.get(id=director_id)
    return render(request, 'person_detail.html', {'persons': director})

def genre_detail(request, genre_id):
    genres = Genre.objects.get(id = genre_id)
    return render(request, 'genre_detail.html', {'genre':genres})

def main(request):
    return render(request, 'main.html')