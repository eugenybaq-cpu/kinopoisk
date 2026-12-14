from .views import *
from django.urls import path

urlpatterns = [
    path('actors/', actor_list, name = 'actor_list'),
    path('directors/', director_list, name = 'director_list'),
    path('genres/', genre_list, name = 'genre_list'),
    path('movies/', movie_list, name = 'movie_list'),
    path('genres/<int:genre_id>', genre_detail, name = 'genre_detail'),
    path('directors/<int:director_id>', director_detail, name = 'director_detail'),
    path('actors/<int:actor_id>', actor_detail, name = 'actor_detail'),
    path('movies/<int:movie_id>', movie_detail, name = 'movie_detail'),
]    
