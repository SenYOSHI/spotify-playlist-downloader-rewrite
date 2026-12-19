from os import listdir
from pydub import AudioSegment

def normalize_audio_level(folder) :
    files = listdir(folder)
    for file in files :
        print(f"normalizing volume for {file}")
        song = AudioSegment.from_file(f"{folder}/{file}")
        song = song - 14
        print(f"max volume = {song.max_dBFS}, normal volume = {song.dBFS}")
        song.export(f"{folder}/{file}")