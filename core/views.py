from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.views import View
from django.contrib.auth.models import User
from .models import ShortURL
import string
import random


def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))


# ---------------- HOME ----------------
def home(request):
    return redirect('login')


# ---------------- LOGIN ----------------
class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'login.html', {"error": "Invalid username or password"})


# ---------------- SIGNUP ----------------
class SignupView(View):
    def get(self, request):
        return render(request, 'signup.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {"error": "User already exists"})

        user = User.objects.create_user(username=username, password=password)
        user.save()
        return redirect('login')


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- DASHBOARD ----------------
def dashboard(request):
    return render(request, "dashboard.html")


# ---------------- ADD URL ----------------
class AddURLView(View):
    def get(self, request):
        return render(request, 'add_url.html')

    def post(self, request):
        title = request.POST.get('title')
        original_url = request.POST.get('original_url')

        if ShortURL.objects.filter(user=request.user).count() >= 5:
            return render(request, 'add_url.html', {"error": "You can only add 5 URLs"})

        short_code = generate_short_code()

        ShortURL.objects.create(
            user=request.user,
            title=title,
            original_url=original_url,
            short_code=short_code
        )

        return redirect('list_urls')


# ---------------- LIST URLS ----------------
def list_urls(request):
    urls = ShortURL.objects.filter(user=request.user)
    return render(request, 'url_list.html', {"urls": urls})


# ---------------- EDIT URL ----------------
class EditURLView(View):
    def get(self, request, id):
        url = get_object_or_404(ShortURL, id=id, user=request.user)
        return render(request, 'edit_url.html', {"url": url})

    def post(self, request, id):
        url = get_object_or_404(ShortURL, id=id, user=request.user)

        url.title = request.POST.get('title')
        url.original_url = request.POST.get('original_url')
        url.save()

        return redirect('list_urls')


# ---------------- DELETE URL ----------------
def delete_url(request, id):
    url = get_object_or_404(ShortURL, id=id, user=request.user)
    url.delete()
    return redirect('list_urls')


# ---------------- REDIRECT SHORT URL ----------------
def redirect_short(request, code):
    url = get_object_or_404(ShortURL, short_code=code)
    return redirect(url.original_url)
