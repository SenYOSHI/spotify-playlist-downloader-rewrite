import pytubefix
from pytubefix import YouTube, Search
from pytubefix.cli import on_progress
from time import sleep
import os
from random import randint

def match_by_duration(results, duration) :
    for result in results :
        if duration - 5 <= result.length < duration + 5 :
            return result.watch_url
def download_song(name, foldername, song_duration) :
    results = Search(name + "lyrics")
    try :
        url = match_by_duration(results.videos, song_duration)
        print(url)
        yt = YouTube(url, on_progress_callback = on_progress)
        stream = yt.streams.filter(only_audio = True).order_by('abr').desc().first() # useless ?
        for i in range(2) :
            try :
                yt.streams.get_audio_only().download(output_path = foldername, filename = f"{name}.m4a")
                return
            except :
                print("Retrying")
                sleep(randint(1,5))
        # if the song failed to download it will reach this point in the function and delete
        # the empty or incomplete file
        os.remove(f"{foldername}/{name}.m4a")
        return name
    except IndexError : #if there are no search results
        print("Song not found")
if __name__ == "__main__" :
    print("this file is for external use")
    print("but here's a demonstration anyways")
    name = "human nature - michael jackson lyrics"
    foldername = "song download demonstration"
    song_duration = 245
    download_song(name, foldername, song_duration)