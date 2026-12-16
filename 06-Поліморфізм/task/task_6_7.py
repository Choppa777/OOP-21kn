"""Задача 6.7 — Media, MediaQueue, Podcast, Song, Video."""

from abc import ABC, abstractmethod

import pytest


class Media(ABC):
    """Base media file with a title and a duration in seconds."""

    def __init__(self, title: str, duration: int):
        """Create a media file."""
        if duration <= 0:
            raise ValueError("Duration must be positive.")

        self.title = title
        self._duration = duration

    def duration(self) -> int:
        """Return duration in seconds."""
        return self._duration

    @abstractmethod
    def play(self) -> str:
        """Play the media."""


class MediaQueue:
    """Queue of media files."""

    def __init__(self):
        """Create an empty queue."""
        self._queue: list[Media] = []

    def add(self, media: Media):
        """Add media to the end of the queue."""
        self._queue.append(media)

    def total_duration(self) -> int:
        """Return duration of all media."""
        return sum(media.duration() for media in self._queue)

    def play_all(self) -> list[str]:
        """Play everything in order."""
        return [media.play() for media in self._queue]


class Podcast(Media):
    """Podcast media file."""

    def play(self) -> str:
        """Play the podcast."""
        return f"Listening to podcast: {self.title}"


class Song(Media):
    """Song media file."""

    def play(self) -> str:
        """Play the song."""
        return f"Playing song: {self.title}"


class Video(Media):
    """Video media file."""

    def play(self) -> str:
        """Play the video."""
        return f"Watching video: {self.title}"


def demo() -> None:
    # total duration
    queue = MediaQueue()
    queue.add(Song('A', 100))
    queue.add(Podcast('B', 200))
    print('queue.total_duration()', "->", queue.total_duration())

    # play all keeps order
    queue = MediaQueue()
    queue.add(Song('A', 100))
    queue.add(Podcast('B', 200))
    print('queue.play_all()', "->", queue.play_all())


# --- тести ---

def test_total_duration():
    queue = MediaQueue()
    queue.add(Song("A", 100))
    queue.add(Podcast("B", 200))

    assert queue.total_duration() == 300


def test_play_all_keeps_order():
    queue = MediaQueue()
    queue.add(Song("A", 100))
    queue.add(Podcast("B", 200))

    assert queue.play_all() == [
        "Playing song: A", "Listening to podcast: B"]


def test_incorrect_duration_fails():
    with pytest.raises(ValueError):
        Song("A", 0)


if __name__ == "__main__":
    demo()
