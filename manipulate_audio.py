from pydub import AudioSegment

audio = AudioSegment.from_wav("output.wav")

audio = audio + 10

audio.export("mashup.mp3",format="mp3")
