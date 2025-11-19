from django.urls import path
from . import views
urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('upload-picture/', views.upload_picture, name='upload_picture'),
    path('settings/', views.settings_view, name='settings'),
    path('toggle-dark/', views.toggle_dark_mode, name='toggle_dark'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
