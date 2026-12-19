from apiconnect import * #there's no function we just need the file to run
from ytdownload import *
from volumenorm import *
import json

def get_url(name) :
    name = name.strip().lower()
    playlists = spotifyObject.current_user_playlists()["items"]
    for playlist in playlists :
        pl_name = playlist['name'].strip().lower()
        if name == pl_name :
            return playlist['external_urls']['spotify']
    return ""
def show_playlists() :
    playlists = spotifyObject.current_user_playlists()["items"]
    for playlist in playlists:
        pl_name = playlist['name'].strip().lower()
        print(pl_name)
def limitby50(number) :
    return 50 if number > 50 else number
while True :
    url = str()
    name = str()
    print("Type your option :\n a - automatic playlist finding with name\n m - manually give the link to your playlist")
    option = input("What do you choose : ")
    while (option != 'a' and option != 'm') :
        print("Type a valid option :\n a - automatic playlist finding with name\n m - manually give the link to your playlist")
        option = input("What do you choose : ")
    if option == 'a' :
        print("Here are all your available playlists : ")
        show_playlists()
        playlist_name = input("Type your playlist name : ")
        url = get_url(playlist_name)
        print(url)
    else :
        url = input("Give a url to your spotify playlist : ")
        playlist_name = spotifyObject.playlist(url)["name"]
    if url != "" :
        total_tracks = spotifyObject.playlist_tracks(url)['total']
        playlist_info = spotifyObject.playlist_items(url)
        offset = 0
        limit = 50
        index = 0
        remaining = []
        for i in range(total_tracks) :
            if index >= limit : # update playlist info to the next 50 or remaining items
                limit = limitby50(total_tracks - offset)
                index = 0
                offset = i
                playlist_info = spotifyObject.playlist_items(url, limit = limit, offset = i)
            song_name = playlist_info['items'][index]['item']['name']
            song_duration_ms = playlist_info['items'][index]['item']['duration_ms']
            artist_name = playlist_info['items'][index]['item']['artists'][0]['name']
            index += 1
            print(f"Downloading {artist_name} - {song_name}")
            non_downloaded = download_song(artist_name + "-" + song_name, playlist_name, song_duration_ms // 1000)
            if non_downloaded : # if it detects that the song wasn't download (as in non_downloaded isn't empty)
                song = {"name": non_downloaded, "duration" : song_duration_ms // 1000}
                print(f"Download of {non_downloaded} failed :(")
                remaining.append(non_downloaded)
            else :
                print("Reducing song's volume to match spotify's normal audio level")
                normalize_audio_level(playlist_name, artist_name + "-" + song_name)
        for song in remaining :
            print(f"Retrying to download {song}")
            tri = download_song(song["name"], playlist_name, song["duration"])
            if not tri :
                print("Reducing song's volume to match spotify's normal audio level")
                normalize_audio_level(playlist_name, artist_name + "-" + song_name)
    print(f"Download of {playlist_name} is done!")
    op = input("Do you wanna exit ?[y/n]")
    if op == 'y' :
        exit()