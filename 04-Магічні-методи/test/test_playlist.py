"""Тести для Playlist (тема 04)."""

import pytest

from playlist import Playlist


def test_len_index_and_slice():
    playlist = Playlist(["a", "b", "c"])

    assert len(playlist) == 3
    assert playlist[0] == "a"
    assert playlist[1:] == Playlist(["b", "c"])


def test_add_returns_new_playlist():
    first = Playlist(["a"])

    result = first + Playlist(["b"])

    assert list(result) == ["a", "b"]
    assert list(first) == ["a"]


def test_iadd_adds_song():
    playlist = Playlist()
    assert not playlist

    playlist += "a"

    assert "a" in playlist


def test_empty_song_fails():
    with pytest.raises(ValueError):
        Playlist([""])
