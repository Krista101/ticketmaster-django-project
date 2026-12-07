from django.urls import path
from . import views

urlpatterns = [
    path('', views.search_page, name='search'),
    #Create favorite
    path('favorite/<str:event_id>/', views.add_favorite, name='add_favorite'),
    #Read favorites
    path('favorites/', views.favorites_list, name='favorites_list'),
    #Update favorites
    path('favorites/edit/<int:favorite_id>/', views.edit_favorite, name='edit_favorite'),
    #Delete favorite
    path('favorites/delete/<int:favorite_id>/', views.delete_favorite, name='delete_favorite'),
]