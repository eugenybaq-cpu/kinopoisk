from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import User

# Create your views here.
def signup(request):
    if request.user.is_authenticated:
        return redirect('main')

    if request.method =='POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        avatar = request.FILES.get('avatar')
        if password != password_confirm:
            return render(request, 'signup.html', {'errors':'Пароли не совпадают'})  

        User.objects.create_user(username=username, email=email, password=password, avatar=avatar)
        return redirect('signin')     

    return render(request, 'signup.html')

def signout(request):
    logout(request)
    return redirect('signin')

def signin(request):
    if request.user.is_authenticated:
            return redirect('catalog')

    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('catalog')
        else:
            return render(request, 'signin.html', {'errors':'Неверный логин или пароль'})
    return render(request, 'signin.html')

def open_profile(request):
    if not request.user.is_authenticated:
        return redirect('signin')
    return render(request, 'profile.html')