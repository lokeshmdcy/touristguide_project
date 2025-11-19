from django.db import models
from django.contrib.auth.models import User


# ----------------------------------------------------------
# TAG MODEL
# ----------------------------------------------------------
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


# ----------------------------------------------------------
# PLACE MODEL
# ----------------------------------------------------------
class Place(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='places/', blank=True, null=True)
    rating = models.FloatField(default=0.0)

    # Place-level tags
    tags = models.ManyToManyField(Tag, blank=True)

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.name


# ----------------------------------------------------------
# MULTIPLE IMAGES FOR ONE PLACE
# ----------------------------------------------------------
class PlaceImage(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='images', null=True)
    image = models.ImageField(upload_to='place_images/')

    def __str__(self):
        return f"Image for {self.place.name if self.place else 'unattached'}"


# ----------------------------------------------------------
# WISHLIST (USER TAGS PER WISHLIST ITEM)
# ----------------------------------------------------------
class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, blank=True)
    added_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'place')

    def __str__(self):
        return f"{self.user.username} -> {self.place.name}"


# ----------------------------------------------------------
# RATINGS
# ----------------------------------------------------------
class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='user_ratings')
    stars = models.IntegerField()
    comment = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'place')


# ----------------------------------------------------------
# USER SUBMITTED PLACES (WAITING FOR ADMIN APPROVAL)
# ----------------------------------------------------------
class PlaceSubmission(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='submitted_places/', blank=True, null=True)
    submitted_on = models.DateTimeField(auto_now_add=True)
    is_reviewed = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# ----------------------------------------------------------
# RECENTLY VIEWED PLACES
# ----------------------------------------------------------
class RecentlyViewed(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    viewed_on = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-viewed_on']


# ----------------------------------------------------------
# SEARCH HISTORY
# ----------------------------------------------------------
class SearchHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    query = models.CharField(max_length=200)
    searched_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-searched_on']


# ----------------------------------------------------------
# TRAVEL HISTORY
# ----------------------------------------------------------
class TravelHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    visited_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} visited {self.place.name}"
