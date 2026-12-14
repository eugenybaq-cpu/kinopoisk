from .views import signin, signup, signout, open_profile
from django.urls import path

urlpatterns = [
    path('signin/', signin, name='signin'),
    path('signup/', signup, name='signup'),
    path('signout/', signout, name='signout'),
    path('profile/', open_profile, name='open_profile'),
]