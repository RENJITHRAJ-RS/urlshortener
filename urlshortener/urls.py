from django.contrib import admin
from django.urls import path
from core.views import (
    home, LoginView, SignupView, logout_view, dashboard,
    AddURLView, list_urls, EditURLView, delete_url, redirect_short
)

urlpatterns = [
    path('', home, name='home'),

    path('admin/', admin.site.urls),

    path('login/', LoginView.as_view(), name='login'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('logout/', logout_view, name='logout'),

    path('dashboard/', dashboard, name='dashboard'),
    path('add-url/', AddURLView.as_view(), name='add_url'),
    path('urls/', list_urls, name='list_urls'),

    path('edit/<int:id>/', EditURLView.as_view(), name='edit_url'),
    path('delete/<int:id>/', delete_url, name='delete_url'),

    path('r/<str:code>/', redirect_short, name='redirect_url'),
]
