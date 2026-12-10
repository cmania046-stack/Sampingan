import yt_dlp

while True:
	link = input("Masukkan link video youtube: ")
	if not link:
		continue
	with yt_dlp.YoutubeDL() as dl:
		dl.download([link])
	