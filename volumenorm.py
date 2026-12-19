from pydub import AudioSegment

def normalize_audio_level(foldername, filename) :
    song = AudioSegment.from_file(f"{foldername}/{filename}.m4a")
    song = song - 14
    song.export(f"{foldername}/{filename}.m4a")
if __name__ == "__main__" :
    print("this file is meant for external use")
    print("but here's a demonstration anyway assuming you've executed ytdownload.py first")
    name = "human nature - michael jackson lyrics"
    foldername = "song download demonstration"
    normalize_audio_level(foldername, name)