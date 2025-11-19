from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User

from .forms import ProfileUpdateForm, RegisterForm, ProfilePictureForm, UserSettingsForm
from .models import UserProfile
from main.models import Wishlist, Rating, Place, SearchHistory, TravelHistory


# -------------------------------
# REGISTER
# -------------------------------
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


# -------------------------------
# LOGIN
# -------------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')

        return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/login.html')


# -------------------------------
# LOGOUT
# -------------------------------
def logout_view(request):
    logout(request)
    return redirect('login')


# -------------------------------
# PROFILE PAGE (MERGED FINAL VERSION)
# -------------------------------
@login_required
def profile_view(request):
    user = request.user
    profile = UserProfile.objects.get(user=user)

    # Wishlist
    wishlist_items = Wishlist.objects.filter(
        user=user
    ).select_related('place').prefetch_related('tags')

    # Ratings
    ratings = Rating.objects.filter(user=user).select_related('place')

    # Collect Tags
    user_tags = set()
    for item in wishlist_items:
        for t in item.tags.all():
            user_tags.add(t.name)

    # Recently Viewed
    try:
        recent = user.recentlyviewed_set.all()[:10]
    except:
        recent = []

    # Search History
    try:
        searches = SearchHistory.objects.filter(user=user)[:15]
    except:
        searches = []

    # Travel History
    visited = TravelHistory.objects.filter(user=user).select_related('place')[:10]

    # Update Profile (image + bio)
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=profile)

    return render(request, 'accounts/profile.html', {
        'user': user,
        'profile': profile,
        'form': form,
        'wishlist_items': wishlist_items,
        'wishlist_count': wishlist_items.count(),
        'ratings': ratings,
        'tags': user_tags,
        'recent': recent,
        'searches': searches,
        'visited': visited
    })


# -------------------------------
# SEPARATE IMAGE UPLOAD PAGE (OPTIONAL)
# -------------------------------
@login_required
def upload_picture(request):
    profile = get_object_or_404(UserProfile, user=request.user)

    if request.method == 'POST':
        form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfilePictureForm(instance=profile)

    return render(request, 'accounts/upload_picture.html', {'form': form})


# -------------------------------
# SETTINGS PAGE
# -------------------------------
@login_required
def settings_view(request):
    if request.method == 'POST':
        form = UserSettingsForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserSettingsForm(instance=request.user)

    return render(request, 'accounts/settings.html', {'form': form})


# -------------------------------
# DARK MODE TOGGLE
# -------------------------------
@login_required
def toggle_dark_mode(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    profile.dark_mode = not profile.dark_mode
    profile.save()
    return redirect(request.META.get('HTTP_REFERER', 'profile'))


# -------------------------------
# ADMIN DASHBOARD
# -------------------------------
@staff_member_required
def admin_dashboard(request):
    total_places = Place.objects.count()
    total_users = User.objects.count()
    total_ratings = Rating.objects.count()
    total_searches = SearchHistory.objects.count()
    total_visits = TravelHistory.objects.count()

    return render(request, 'admin/dashboard.html', {
        'total_places': total_places,
        'total_users': total_users,
        'total_ratings': total_ratings,
        'total_searches': total_searches,
        'total_visits': total_visits
    })
