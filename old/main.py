from apiconnect import *
from ytdownload import *
from volumenorm import *

def get_url(name) :
    playlists = spotifyObject.current_user_playlists()["items"]
    for playlist in playlists :
        pl_name = playlist['name'].strip().lower()
        if name.strip().lower() == pl_name:
            return playlist['external_urls']['spotify']
    return "doesn't exist"
def limitby50(number) :
    if number > 50 :
        return 50
    return number

playlist_name = input("give the name of your playlist : ")
playlist_url = get_url(playlist_name)
print(playlist_url)
if playlist_url != "doesn't exist" :
    total_tracks = spotifyObject.playlist_tracks(playlist_url)['total']
    playlist_info = spotifyObject.playlist_items(playlist_url)
    offset = 0
    nlimit = 50
    index = 0
    remaining = []
    for i in range(total_tracks) :
        if index >= nlimit : # update playlist data to the next 50 or remaining songs if the index gets to 50
            nlimit = limitby50(total_tracks - offset)
            index = 0
            offset = i
            playlist_info = spotifyObject.playlist_items(playlist_url, limit=nlimit, offset=i)
        song_name = playlist_info['items'][index]['item']['name']
        song_duration_ms = playlist_info['items'][index]['item']['duration_ms']
        artist_name = playlist_info['items'][index]['item']['artists'][0]['name']
        index += 1
        print(f"Downloading {artist_name} - {song_name} with length {song_duration_ms // 1000} seconds\n")
        nondownloaded = download_song(artist_name +" - "+song_name, playlist_name, song_duration_ms // 1000)
        if nondownloaded :
            remaining.append(nondownloaded)
    # this block of code is for retries
    for song in remaining :
        print(f"retrying to download {song}")
        download_song(song, playlist_name)
    normalize_audio_level(playlist_name)
    print("Download done !")
else :
    print("this playlist doesn't exist in your library")
input("")