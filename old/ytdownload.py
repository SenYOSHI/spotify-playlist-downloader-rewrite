import pytubefix
from pytubefix import YouTube, Search
from pytubefix.cli import on_progress
import os
if __name__ == "__main__" :
    print("this file is for external use and doesn't work on it's own")
    exit()
def match_by_duration(results,duration) :
    for result in results :
        if duration - 5 <= result.length < duration + 5 :
            return result.watch_url
def download_song(name,foldername, song_duration) :
    results = Search(name + "lyrics")
    try :
        url = match_by_duration(results.videos, song_duration)
        print(url)
        yt = YouTube(url, on_progress_callback=on_progress) # downloads audio
        stream = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
        for i in range(2) :
            try :
                yt.streams.get_audio_only().download(output_path=foldername, filename=f"{name}.m4a")
                return
            except Exception as e :
                print("retrying for error = ", e)
        os.remove(f"{foldername}/{name}.m4a")
        return name
    except IndexError :
        print("song not found")