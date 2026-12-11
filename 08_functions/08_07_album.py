# Album 
# Robert Pride
# difficulty 5/10


def make_album(artist_name, album_title, number_of_songs=None):
	"""Return a dictionary describing a music album."""
	album = {"artist": artist_name, "title": album_title}
	if number_of_songs is not None:
		album["number_of_songs"] = number_of_songs
	return album


print(make_album("Taylor Swift", "1989"))
print(make_album("The Beatles", "Abbey Road"))
print(make_album("Beyoncé", "Lemonade"))
print(make_album("Adele", "21", 11))

