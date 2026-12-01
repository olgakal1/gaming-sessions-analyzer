from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

from analytics import quit_streaks


IMAGES_DIR = Path(__file__).resolve().parent / "images"


def save_chart(fig, filename):
    IMAGES_DIR.mkdir(exist_ok=True)
    file_path = IMAGES_DIR / filename
    fig.tight_layout()
    fig.savefig(file_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {file_path}")
    return file_path


def plot_playtime_by_genre(sessions, games):
    """Total gameplay duration in minutes, grouped by genre."""
    playtime = defaultdict(int)

    for session in sessions:
        genre = games[session[2]][1]
        playtime[genre] += session[4]

    if not playtime:
        print("No playtime data to plot.")
        return

    genres = sorted(playtime, key=playtime.get, reverse=True)
    minutes = [playtime[genre] for genre in genres]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(genres, minutes)
    ax.bar_label(bars, padding=3)
    ax.set_title("Total Playtime by Genre")
    ax.set_ylabel("Playtime (minutes)")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)

    return save_chart(fig, "playtime_by_genre.png")


def plot_avg_duration_by_player(player_stats):
    """Average session duration in minutes for each player."""
    averages = {
        player_id: stats["total_duration"] / stats["sessions"]
        for player_id, stats in player_stats.items()
        if stats["sessions"] > 0
    }

    if not averages:
        print("No player data to plot.")
        return

    players = sorted(averages, key=averages.get, reverse=True)
    durations = [averages[player_id] for player_id in players]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(players, durations)
    ax.set_title("Average Session Duration by Player")
    ax.set_ylabel("Average duration (minutes)")
    ax.tick_params(axis="x", labelrotation=45)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)

    return save_chart(fig, "avg_duration_by_player.png")


def plot_quit_streaks(sessions):
    """Longest consecutive early-quit streak for each player."""
    streaks = quit_streaks(sessions, 1)
    longest_streak = {}

    for row in streaks:
        player_id = row[1]
        streak_length = row[5]
        longest_streak[player_id] = max(
            longest_streak.get(player_id, 0), streak_length
        )

    if not longest_streak:
        print("No early quit streaks to plot.")
        return

    players = sorted(longest_streak, key=longest_streak.get, reverse=True)
    lengths = [longest_streak[player_id] for player_id in players]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(players, lengths)
    ax.bar_label(bars, padding=3)
    ax.set_title("Longest Early-Quit Streak by Player")
    ax.set_ylabel("Consecutive early quits")
    ax.tick_params(axis="x", labelrotation=45)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)

    return save_chart(fig, "quit_streaks.png")


def plot_sessions_by_genre(sessions, games):
    """Percentage of gaming sessions in each genre."""
    session_counts = Counter(games[session[2]][1] for session in sessions)

    if not session_counts:
        print("No session data to plot.")
        return

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(
        list(session_counts.values()),
        labels=list(session_counts.keys()),
        autopct="%1.1f%%",
        startangle=90,
    )
    ax.set_title("Gaming Sessions Distribution by Genre")
    ax.axis("equal")

    return save_chart(fig, "sessions_by_genre.png")
