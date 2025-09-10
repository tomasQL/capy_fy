from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template.loader import render_to_string
import requests
import base64

CLIENT_ID = ""
CLIENT_SECRET = ""

ENCODED_CLIENT_SECRET = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode('utf-8')).decode('utf-8')
#   Otra forma de codificar y decodificar el secreto de string a bytes
#   ENCODED_CLIENT_SECRET = base64.b64encode(f"{CLIENT_ID}")
#   ENCODED_CLIENT_SECRET = ENCODED_CLIENT_SECRET.decode('utf-8')

SPOTIFY_AUTH_URL = "https://accounts.spotify.com/authorize"
SPOTIFY_TOKEN_URL = "https://accounts.spotify.com/api/token"

REDIRECT_URI = "ngrok"
SCOPE = "playlist-read-collaborative playlist-modify-public playlist-modify-private playlist-read-private user-library-read user-library-modify"
RESPONSE_TYPE = 'code'
GRANT_TYPE = 'authorization_code'

def tokeninit(request):
    authorize_url = 'https://accounts.spotify.com/en/authorize?response_type={}&client_id={}&redirect_uri={}&scope={}&show_dialog=TRUE'.format(RESPONSE_TYPE,CLIENT_ID,REDIRECT_URI,SCOPE)
    return redirect(authorize_url)

def callback(request):
    token_url = SPOTIFY_TOKEN_URL
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Authorization': 'Basic '+'{}'.format(ENCODED_CLIENT_SECRET)
    }
    body = {
        'code': request.GET.get('code'),
        'redirect_uri': REDIRECT_URI,
        'grant_type': GRANT_TYPE
    }
    post_response = requests.post(token_url, headers=headers, data=body)
    context = {'token': post_response.json()}
    html = render_to_string('capymusic/tokenizer_refresher.html', context)
    return HttpResponse(html)