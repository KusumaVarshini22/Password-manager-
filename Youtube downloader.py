from pytube import YouTube

def download():
    url = input("YouTube Link: ")
    yt = YouTube(url)
    print("Title:", yt.title)
    print("1. Highest Quality Video")
    print("2. Audio Only (MP3)")
    ch = input("Choose 1/2: ")
    if ch == "1":
        stream = yt.streams.get_highest_resolution()
    else:
        stream = yt.streams.filter(only_audio=True).first()
    print("Downloading...")
    stream.download()
    print("Downloaded Successfully!")

download()
