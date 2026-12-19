import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
from flask import Flask, request
import threading
import webbrowser
import os
from time import sleep


if __name__ == "__main__" :
    print("this file is intended for external use")
    exit()

load_dotenv()
app = Flask(__name__)
oauth = SpotifyOAuth(client_id = os.getenv("CLIENTID"), client_secret = os.getenv("CLIENTSECRET"),
                     redirect_uri = os.getenv("REDIRECT_URL"), scope = "playlist-read-private",
                     cache_path = ".spotify_cache")
@app.route("/callback")
def callback() :
    error = request.args.get("error")
    if error :
        return f"Spotify authorization failed : {error}", 400
    code = request.args.get("code")
    if not code :
        return "Missing authorization code", 400
    oauth.get_access_token(code)
    return "Authentication successful !"
def start_server() :
    app.run(port = 8888, use_reloader = False)
threading.Thread(target = start_server, daemon = True).start()

token = oauth.validate_token(oauth.cache_handler.get_cached_token())
if not token :
    webbrowser.open(oauth.get_authorize_url())
    print("Waiting for authentication...")
    for i in range(60) :
        token = oauth.validate_token(oauth.cache_handler.get_cached_token())
        if token :
            print("token found")
            break
        sleep(0.5)
    if not token :
        raise TimeoutError("Timed out waiting for authentication")
spotifyObject = spotipy.Spotify(auth_manager=oauth)
user = spotifyObject.current_user()
print("Connection successful! welcome ", user["display_name"])