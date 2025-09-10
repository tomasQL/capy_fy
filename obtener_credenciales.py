import base64
import requests
import json
CLIENT_ID = ""
CLIENT_SECRET = ""
URL = "https://accounts.spotify.com/api/token?grant_type=client_credentials"

encoded = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode('utf-8')).decode('utf-8')
#   encoded = base64.b64encode('')
headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Authorization': 'Basic '+encoded
}

response = requests.request("POST", URL, headers=headers).json()


print(json.dumps(response, indent=4))