# Music Library System

A Python `Song` class that represents individual songs and keeps library-wide statistics: total songs, unique artists and genres, and how many songs belong to each genre and artist.

![Tests passing](screenshot.png)

## Features

### Song
- Instance attributes: `name`, `artist`, `genre`
- Class attributes: `count`, `genres`, `artists`, `genre_count`, `artist_count`
- Class methods, called automatically when a song is created:
  - `add_song_to_count()` increases the song count by one
  - `add_to_genres(genre)` adds a genre if it is new
  - `add_to_artists(artist)` adds an artist if they are new
  - `add_to_genre_count(genre)` increases the number of songs in that genre
  - `add_to_artists_count(artist)` increases the number of songs by that artist

## Installation

```bash
git clone https://github.com/Evans324/python-music-library-system-lab.git
cd python-music-library-system-lab
pipenv install
pipenv shell
```

## Usage

```python
from song import Song

Song("99 Problems", "Jay Z", "Rap")
Song("Halo", "Beyonce", "Pop")

print(Song.count)         # 2
print(Song.genres)        # ['Rap', 'Pop']
print(Song.genre_count)   # {'Rap': 1, 'Pop': 1}
print(Song.artist_count)  # {'Jay Z': 1, 'Beyonce': 1}
```

## Running the tests

```bash
pytest
```

## Author

Evans