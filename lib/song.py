#!/usr/bin/env python3

class Song:
    """A song, plus class-level statistics about every song created."""

    # Class attributes shared by all songs
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the library statistics every time a song is created
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increase the total number of songs by one
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Keep only unique genres
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Keep only unique artists
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Add the genre with 1 if new, otherwise add 1 to its count
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Add the artist with 1 if new, otherwise add 1 to their count
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
