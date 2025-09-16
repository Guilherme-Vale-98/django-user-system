from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User
from .forms import UserForm

def user_list(request):
    users = User.objects.all()
    return render(request, "users/user_list.html", {"users": users})

def user_add(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuário cadastrado com sucesso!")
            form = UserForm() 
            return render(request, "users/add_user.html", {"form": form})
    else:
        form = UserForm()

    return render(request, "users/add_user.html", {"form": form})