from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegistrationForm, LoginForm


def home(request):
    posts = [
        {
            "author": "Jogesh",
            "title": "Blog Post 1",
            "content": "First Post Content",
            "date_posted": "April 20, 2018",
        },
        {
            "author": "Dibya",
            "title": "Blog Post 2",
            "content": "Second Post Content",
            "date_posted": "April 21, 2018",
        },
    ]
    return render(request, "home.html", {"posts": posts})


def about(request):
    return render(request, "about.html", {"title": "About"})


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get("username")
            messages.success(
                request, f"Account Created for {username}! Please log in."
            )
            return redirect("login")
    else:
        form = RegistrationForm()
    return render(request, "register.html", {"title": "Register", "form": form})


def user_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("email")
            password = form.cleaned_data.get("password")
            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None
            
            if user is not None:
                login(request, user)
                messages.success(request, "You have been logged in!")
                return redirect("home")
            else:
                messages.error(
                    request, "Login Unsuccessful. Please check email and password."
                )
    else:
        form = LoginForm()
    return render(request, "login.html", {"title": "Login", "form": form})


def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out!")
    return redirect("home")
