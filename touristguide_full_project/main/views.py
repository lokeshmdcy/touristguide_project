from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Place, PlaceImage, PlaceSubmission, RecentlyViewed, SearchHistory, Tag, TravelHistory, Wishlist
from .forms import PlaceSubmissionForm


def home(request):
    top_places = Place.objects.order_by('-rating')[:8]
    return render(request, 'main/home.html', {'top_places': top_places})


@login_required
def place_list(request):
    places = Place.objects.all()
    return render(request, 'main/places.html', {'places': places})


def place_detail(request, place_id):
    place = get_object_or_404(Place, id=place_id)

    # Save in Recently Viewed
    if request.user.is_authenticated:
        RecentlyViewed.objects.update_or_create(user=request.user, place=place)

    # Place tags
    tags = place.tags.all()

    # Check bookmarked places for bookmark icon
    bookmarked_places = []
    if request.user.is_authenticated:
        bookmarked_places = Wishlist.objects.filter(user=request.user).values_list('place_id', flat=True)

    return render(request, 'main/place_detail.html', {
        'place': place,
        'tags': tags,
        'bookmarked_places': bookmarked_places
    })


@login_required
def add_tag_to_place(request, place_id):
    place = get_object_or_404(Place, id=place_id)

    if request.method == "POST":
        tag_name = request.POST.get('tag_name')

        if tag_name:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            place.tags.add(tag)

    return redirect('place_detail', place_id=place_id)


@login_required
def toggle_bookmark(request, place_id):
    place = get_object_or_404(Place, id=place_id)

    wishlist_item, created = Wishlist.objects.get_or_create(
        user=request.user,
        place=place
    )

    if not created:
        wishlist_item.delete()  # Unbookmark

    return redirect('place_detail', place_id=place_id)


def intelligent_recommend(request):
    """A simple recommendation view: prefer user's wishlist places, otherwise top-rated."""
    if request.user.is_authenticated:
        wishlist_place_ids = Wishlist.objects.filter(user=request.user).values_list('place_id', flat=True)
        if wishlist_place_ids:
            places = Place.objects.filter(id__in=wishlist_place_ids).order_by('-rating')[:10]
        else:
            places = Place.objects.order_by('-rating')[:10]
    else:
        places = Place.objects.order_by('-rating')[:10]

    return render(request, 'main/intelligent_recommend.html', {'places': places})


@login_required
def submit_place(request):
    if request.method == 'POST':
        form = PlaceSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.user = request.user
            submission.save()
            # images field in the form is for file uploads; application may handle them later
            return render(request, 'main/submission_success.html')
    else:
        form = PlaceSubmissionForm()

    return render(request, 'main/submit_place.html', {'form': form})


def chatbot_view(request):
    return render(request, 'main/chatbot.html')


@login_required
def mark_visited(request, place_id):
    place = get_object_or_404(Place, id=place_id)
    TravelHistory.objects.get_or_create(user=request.user, place=place)
    return redirect('place_detail', place_id=place_id)
