from pathlib import Path
import pytest

from data_loader import load_sessions, load_games
from analytics import*


@pytest.fixture(scope="module")
def data():
    root = Path(__file__).resolve().parents[1]
    sessions = load_sessions(root / "data/tiny/sessions.csv")
    games = load_games(root / "data/tiny/games.csv")

    return sessions, games


def test_data_loading(data):
    sessions, games = data
    assert len(sessions) == 60
    assert len(games) == 8


def test_avg_duration(data):
    sessions, games = data
    stats = build_player_stats(sessions, games)
    results = avg_duration(stats, 30, 60)
    assert len(results) == 4
    assert results[0][0] == "U00001"
    assert results[0][1] == 42.5


def test_top_duration(data):
    sessions, games = data
    results = top_duration(sessions, games, 10, "Action")
    assert len(results) == 4
    assert results[0][0] == "U00002"


def test_quit_streaks(data):
    sessions, games = data
    results = quit_streaks(sessions, 3)
    assert len(results) == 2


def test_dominance(data):
    sessions, games = data
    results = dominance(sessions, games, "Action")
    assert len(results) == 1
    assert results[0][0] == "G0002"


def test_iceberg(data):
    sessions, games = data
    results = iceberg(sessions, games, 20, 0.5, "Action")
    assert results == []


def test_similar_games(data):
    sessions, games = data
    results = similar_games(sessions, games, 0.98)
    assert len(results) == 1


def test_proximity_events(data):
    sessions, games = data
    results = proximity_events(sessions, games, 0.02)
    assert len(results) == 18
