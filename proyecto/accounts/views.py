from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .forms import RegisterForm
from .models import Profile
from assets.models import Asset, Comment


# 🧾 Registro
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


# 🔐 Inicio de sesión
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


# 🚪 Cierre de sesión
def logout_view(request):
    logout(request)
    return redirect('index')


# 👤 Perfil del usuario autenticado
@login_required
def profile_view(request):
    user = request.user
    profile, created = Profile.objects.get_or_create(user=user)

    # Assets del usuario
    user_assets = Asset.objects.filter(author=user).order_by('-created_at')

    # Comentarios recibidos (en sus assets)
    comments_list = Comment.objects.filter(asset__author=user).order_by('-created_at')

    # Paginación de comentarios
    paginator = Paginator(comments_list, 5)
    page_number = request.GET.get('page')
    comments = paginator.get_page(page_number)

    return render(request, 'profile.html', {
        'user': user,
        'profile': profile,
        'user_assets': user_assets,
        'comments': comments,
    })


# 🌍 Perfil público (de otros usuarios)
def public_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, created = Profile.objects.get_or_create(user=profile_user)

    assets = Asset.objects.filter(author=profile_user)
    comments_list = Comment.objects.filter(asset__author=profile_user).order_by('-created_at')

    paginator = Paginator(comments_list, 5)
    page_number = request.GET.get('page')
    comments = paginator.get_page(page_number)

    return render(request, 'accounts/public_profile.html', {
        'profile_user': profile_user,
        'profile': profile,
        'assets': assets,
        'comments': comments,
    })


# ✏️ Editor de perfil
@login_required
def edit_profile(request):
    user = request.user
    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        bio = request.POST.get("bio")
        avatar = request.FILES.get("avatar")

        # Actualiza datos del usuario
        user.username = username
        user.email = email
        user.save()

        # Actualiza datos del perfil
        profile.bio = bio
        if avatar:
            profile.avatar = avatar
        profile.save()

        messages.success(request, "✅ Perfil actualizado correctamente.")
        return redirect("profile")

    return render(request, "edit_profile.html", {
        "user": user,
        "profile": profile
    })
