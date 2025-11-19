from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('places/', views.place_list, name='places'),
    path('place/<int:place_id>/', views.place_detail, name='place_detail'),
    path('place/<int:place_id>/add_tag/', views.add_tag_to_place, name='add_tag_to_place'),
    path('bookmark/<int:place_id>/', views.toggle_bookmark, name='toggle_bookmark'),
    path('recommendations/', views.intelligent_recommend, name='intelligent_recommend'),
    path('submit-place/', views.submit_place, name='submit_place'),
    path('chatbot/', views.chatbot_view, name='chatbot'),
    path('visited/<int:place_id>/', views.mark_visited, name='mark_visited'),
]
