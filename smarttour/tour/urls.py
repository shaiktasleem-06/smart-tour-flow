from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from tour import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('attractions/', views.attraction_list, name='attraction_list'),
    path('attractions/create/', views.attraction_create, name='attraction_create'),
    path('attractions/update/<int:pk>/', views.attraction_update, name='attraction_update'),
    path('attractions/delete/<int:pk>/', views.attraction_delete, name='attraction_delete'),
    path('virtual-tours/', views.virtual_tours, name='virtual_tours'),


    path('tour/', views.start, name='start'),
]