"""Тести до задачі 6.7."""

import pytest

from task_6_7 import MediaQueue, Podcast, Song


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
