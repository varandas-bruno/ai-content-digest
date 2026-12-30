from app.core.sources.youtube import get_video_id
import pytest


def test_link_shorts():
    url = "https://www.youtube.com/shorts/xyz789"

    resultado = get_video_id(url)

    assert resultado == "xyz789"

def test_link_watch_com_tempo():
    url = "https://www.youtube.com/watch?v=abc123&t=42s"

    resultado = get_video_id(url)

    assert resultado == "abc123"


def test_link_curto():
    url = "https://youtu.be/abc123"

    resultado = get_video_id(url)

    assert resultado == "abc123"

def test_link_de_canal_da_erro():
    with pytest.raises(ValueError):
        get_video_id("https://www.youtube.com/@canal")