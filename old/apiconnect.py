import spotipy
from dotenv import load_dotenv
if __name__ == "__main__" :
    print("this file is for external use and doesn't work on it's own")
    exit()
load_dotenv()

'''username     = "31hwdjbtlqmccakiqjazhd3bxkaa"
clientid     = "da8b97c7a97a4addbd33a7b4c7de89e4"
clientsecret = "9506a32104434bb4a4a0728f59fb096a"
redirect_url = "https://google.com/callback"'''

oauth_object = spotipy.SpotifyOAuth(CLIENTID, CLIENTSECRET, REDIRECT_URL, scope="playlist-read-private")
token_dict = oauth_object.get_access_token()
token = token_dict['access_token']
spotifyObject = spotipy.Spotify(auth=token)
user_name = spotifyObject.current_user()
print("connection successful")