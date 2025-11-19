from django.contrib import admin
from .models import Place, PlaceImage, Tag, Wishlist, Rating, PlaceSubmission, RecentlyViewed, SearchHistory, TravelHistory

class PlaceImageInline(admin.TabularInline):
    model = PlaceImage
    extra = 1

class PlaceAdmin(admin.ModelAdmin):
    inlines = [PlaceImageInline]

admin.site.register(Place, PlaceAdmin)
admin.site.register(PlaceImage)
admin.site.register(Tag)
admin.site.register(Wishlist)
admin.site.register(Rating)
admin.site.register(PlaceSubmission)
admin.site.register(RecentlyViewed)
admin.site.register(SearchHistory)
admin.site.register(TravelHistory)
