# user albums 
# Robert pride 
# difficulty 9/10 - for some reason everything was red so i used ai 





def make_album(artist, title):
	"""Return a dictionary describing an album."""
	return {"artist": artist, "title": title}


while True:
	artist = input("Enter an album artist (or 'quit' to stop): ")
	if artist.lower() == "quit":
		break

	title = input("Enter an album title (or 'quit' to stop): ")
	if title.lower() == "quit":
		break

	album = make_album(artist, title)
	print(album)

