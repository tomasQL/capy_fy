from django.urls import path
from capymusic import views, token_refresher

urlpatterns = [

path('', views.inicio ,name="incio"),    
#   path('acercade/', views.about ,name="acercade"),
path('playlist/<str:id>', views.playlist ,name="playlist"),
path('artista/<str:id>', views.artista ,name='artista'),
path('buscar_artista/', views.buscar_artista ,name='buscar_artist'),
path('album/<str:id>', views.album ,name='album'),
path('audio/<str:id>', views.audio ,name='audio'),
path('tokeninit', token_refresher.tokeninit, name='token_init'),
path('callback', token_refresher.callback, name='callback')
]