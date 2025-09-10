from django.shortcuts import render, redirect
from django.http.response import JsonResponse
import json
import requests
from django.views.generic import TemplateView


# Create your views here.

#   Cabecera con el token de autorización de SpotifyAPI
headers = {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer BQAep87TT4F7o8DZCQIj1a2ShmVuqISJnINyUyU6hjc8nuWe01UJo_dxzOdknT952wvdqcecQ9kpOYQR8sWGnYgxU2PDP6jniUBpdpPZV-7mPlhojYUCQ-GrwpTJR3oXgpY_dAIBKiu8Uc6ACVVfIllfpT9yXkJQaoXy4J3RQcQqI_7dETehdQr6Xa1Felsiw_x2pgA-h8nNfY5jJKCYVw0wzyUtS6GOwairaVVOYYvb0vn0FDSkR-GEYkZ2veYF3GaV-K0kqgG6rlMRsM3FdcABPwxQx_g08mUPsbt0pOG8V-VFmg'
}

def inicio(request):
    data = requests.get("https://api.spotify.com/v1/browse/featured-playlists?limit=3", headers=headers)
    data1 = requests.get("https://api.spotify.com/v1/browse/new-releases?limit=3", headers=headers)
    status_code=data.status_code
    data=data.json()
    data1=data1.json()
    if status_code==200:
        data=data['playlists']['items']
        data1=data1['albums']['items']
        return render(request, 'capymusic/inicio.html', {
            "data": data,"data1":data1})
    else:
        return render(request, 'capymusic/error.html', {
            "data": data,"message":data['error']['message']})

def playlist(request, id):
    data = requests.get(f'https://api.spotify.com/v1/playlists/{id}', headers=headers)
    status_code = data.status_code
    data = data.json()
    if status_code == 200:
        return render(request, 'capymusic/playlist.html')
    else: 
        return render(request, 'capymusic/error.html', {
            "data": data,"message":data['error']['message']})

def album(request, id):
    pass

def artista(request, id):
    pass

def buscar_artista(request):
    pass

def audio(request, id):
    pass








