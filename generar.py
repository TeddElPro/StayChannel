import random

ids = [l.strip() for l in open("videos.txt") if l.strip()]
random.shuffle(ids)

with open("playlist.m3u8", "w") as f:
    f.write("#EXTM3U\n")
    for i in ids:
        f.write(f"#EXTINF:-1,{i}\nhttps://www.youtube.com/watch?v={i}\n")
