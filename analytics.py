from datetime import datetime
from math import sqrt


def find_game(game_id, games):
    return games[game_id]

def match_session_game(session, games):
    game_id = session[2]

    return games[game_id]

def build_player_stats(sessions, games, genre=None):
    player_stats = {}

    for session in sessions:

        game_info = match_session_game(session, games)
        session_genre = game_info[1]

        if genre is not None and session_genre != genre:
            continue

        player_id = session[1]

        if player_id not in player_stats:
            player_stats[player_id] = {
                "total_duration": 0,
                "sessions": 0
            }

        player_stats[player_id]["total_duration"] += session[4]
        player_stats[player_id]["sessions"] += 1

    return player_stats

def avg_duration(player_stats, V1, V2):

    if V1 < 0 or V1 >= V2:
        raise ValueError("Invalid parameters: 0 <= V1 < V2")

    results = []

    for player_id in player_stats:

        total_duration = player_stats[player_id]["total_duration"]
        session_count = player_stats[player_id]["sessions"]

        average_duration = total_duration / session_count

        if V1 < average_duration <= V2:
            results.append([player_id, average_duration, session_count])

    results.sort()

    return results

def get_average(row):
    return row[1]

def top_duration(sessions, games, K, genre):

    if type(K) != int or K <= 0:
        raise ValueError("K must be a positive integer")

    genre_found = False

    for game_id in games:
        if games[game_id][1] == genre:
            genre_found = True
            break

    if genre_found == False:
        raise ValueError("Unknown genre")

    genre_stats = build_player_stats(sessions, games, genre)

    results = []

    for player_id in genre_stats:

        total_duration = genre_stats[player_id]["total_duration"]
        session_count = genre_stats[player_id]["sessions"]

        average_duration = total_duration / session_count

        results.append([player_id, average_duration, session_count])

    results.sort()

    results.sort(key=get_average, reverse=True)

    return results[:K]


def get_session_order(session):
    return (session[3], session[0])

def get_streak_order(row):
    return (row[1], row[3], row[0])


def quit_streaks(sessions, W):

    if type(W) != int or W <= 0:
        raise ValueError("W must be a positive integer")

    player_sessions = {}

    for session in sessions:
        player_id = session[1]

        if player_id not in player_sessions:
            player_sessions[player_id] = []

        player_sessions[player_id].append(session)

    for player_id in player_sessions:
        player_sessions[player_id].sort(key=get_session_order)

    results = []

    for player_id in player_sessions:

        streak_length = 0
        first_session = None
        last_session = None
        previous_date = None

        for session in player_sessions[player_id]:

            current_date = datetime.fromisoformat(session[3]).date()

            if previous_date is not None:
                days_difference = (current_date - previous_date).days

                if days_difference > 1:
                    if streak_length >= W:
                        results.append([
                            first_session[0],
                            player_id,
                            last_session[0],
                            first_session[3],
                            last_session[3],
                            streak_length
                        ])
                    streak_length = 0

            if session[8] == True:

                if streak_length == 0:
                    first_session = session

                streak_length += 1
                last_session = session

            else:
                if streak_length >= W:
                    results.append([
                        first_session[0],
                        player_id,
                        last_session[0],
                        first_session[3],
                        last_session[3],
                        streak_length
                    ])

                streak_length = 0

            previous_date = current_date

        if streak_length >= W:
            results.append([
                first_session[0],
                player_id,
                last_session[0],
                first_session[3],
                last_session[3],
                streak_length
            ])

    results.sort(key=get_streak_order)

    return results


def build_game_stats(sessions, games, genre):

    game_stats = {}

    for session in sessions:

        game_id = session[2]
        player_id = session[1]

        game_info = match_session_game(session, games)

        if game_info[1] != genre:
            continue

        if game_id not in game_stats:
            game_stats[game_id] = {
                "total_duration": 0,
                "sessions": 0,
                "quits": 0,
                "players": set()
            }

        game_stats[game_id]["total_duration"] += session[4]
        game_stats[game_id]["sessions"] += 1

        if session[8] == True:
            game_stats[game_id]["quits"] += 1

        game_stats[game_id]["players"].add(player_id)

    return game_stats



def dominates(game_a, game_b):

    avg_a = game_a["total_duration"] / game_a["sessions"]
    avg_b = game_b["total_duration"] / game_b["sessions"]

    quit_a = game_a["quits"] / game_a["sessions"]
    quit_b = game_b["quits"] / game_b["sessions"]

    players_a = len(game_a["players"])
    players_b = len(game_b["players"])

    if avg_a >= avg_b and quit_a <= quit_b and players_a >= players_b:
        if avg_a > avg_b or quit_a < quit_b or players_a > players_b:
            return True

    return False



def dominance(sessions, games, genre):

    valid_genres = {game[1] for game in games.values()}

    if genre not in valid_genres:
        raise ValueError("Unknown genre")

    game_stats = build_game_stats(sessions, games, genre)
    result = []

    for game_a in game_stats:

        is_dominated = False

        for game_b in game_stats:

            if game_a == game_b:
                continue

            if dominates(game_stats[game_b], game_stats[game_a]):
                is_dominated = True
                break

        if not is_dominated:

            stats = game_stats[game_a]

            avg_duration = stats["total_duration"] / stats["sessions"]
            quit_ratio = stats["quits"] / stats["sessions"]
            players = len(stats["players"])

            result.append([
                game_a,
                games[game_a][0],
                games[game_a][1],
                avg_duration,
                quit_ratio,
                players
            ])

    return result

def iceberg(sessions, games, K, S, genre):

    if not isinstance(K, int) or isinstance(K, bool) or K < 1:
        raise ValueError("Invalid K")

    if S < 0:
        raise ValueError("Invalid S")

    valid_genres = {game[1] for game in games.values()}

    if genre not in valid_genres:
        raise ValueError("Unknown genre")

    game_stats = {}
    result = []

    for session in sessions:

        game_id = session[2]
        game_info = match_session_game(session, games)

        if game_info[1] != genre or session[8] == True:
            continue

        if game_id not in game_stats:
            game_stats[game_id] = {
                "completed_sessions": 0,
                "total_achievements": 0
            }

        game_stats[game_id]["completed_sessions"] += 1
        game_stats[game_id]["total_achievements"] += session[7]

    for game_id in game_stats:

        stats = game_stats[game_id]

        completed_sessions = stats["completed_sessions"]
        avg_achievements = stats["total_achievements"] / completed_sessions

        if completed_sessions >= K and avg_achievements > S:
            result.append([
                game_id,
                games[game_id][0],
                games[game_id][1],
                completed_sessions,
                avg_achievements
            ])

    result.sort(key=lambda row: row[0])

    return result

def similar_games(sessions, games, THETA):

    if not 0 <= THETA <= 1:
        raise ValueError("Invalid THETA")

    daily_duration = {}
    result = []

    for session in sessions:

        game_id = session[2]
        date = session[3][:10]
        duration = session[4]

        if game_id not in daily_duration:
            daily_duration[game_id] = {}

        if date not in daily_duration[game_id]:
            daily_duration[game_id][date] = 0

        daily_duration[game_id][date] += duration

    game_ids = list(daily_duration.keys())

    for i in range(len(game_ids)):
        for j in range(i + 1, len(game_ids)):

            game_a = game_ids[i]
            game_b = game_ids[j]

            if games[game_a][1] != games[game_b][1]:
                continue

            days = set(daily_duration[game_a]) | set(daily_duration[game_b])

            dot_product = 0
            sum_a = 0
            sum_b = 0

            for day in days:

                a = daily_duration[game_a].get(day, 0)
                b = daily_duration[game_b].get(day, 0)

                dot_product += a * b
                sum_a += a ** 2
                sum_b += b ** 2

            if sum_a == 0 or sum_b == 0:
                continue

            similarity = dot_product / (sqrt(sum_a) * sqrt(sum_b))
            similarity = max(0, min(1, similarity))

            if similarity >= THETA:

                if game_a > game_b:
                    game_a, game_b = game_b, game_a

                result.append([
                    game_a,
                    game_b,
                    games[game_a][1],
                    similarity
                ])

    result.sort(key=lambda row: (-row[3], row[0], row[1]))

    return result

def proximity_events(sessions, games, D):

    if D <= 0:
        raise ValueError("Invalid D")

    daily_stats = {}
    result = []

    for session in sessions:

        game_id = session[2]
        date = session[3][:10]

        key = (date, game_id)

        if key not in daily_stats:
            daily_stats[key] = {
                "matches": 0,
                "wins": 0,
                "quits": 0,
                "sessions": 0
            }

        daily_stats[key]["matches"] += session[5]
        daily_stats[key]["wins"] += session[6]
        daily_stats[key]["sessions"] += 1

        if session[8] == True:
            daily_stats[key]["quits"] += 1

    keys = list(daily_stats.keys())

    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):

            date_a, game_a = keys[i]
            date_b, game_b = keys[j]

            if date_a != date_b:
                continue

            if games[game_a][1] != games[game_b][1]:
                continue

            stats_a = daily_stats[keys[i]]
            stats_b = daily_stats[keys[j]]

            if stats_a["matches"] == 0 or stats_b["matches"] == 0:
                continue

            w_a = stats_a["wins"] / stats_a["matches"]
            w_b = stats_b["wins"] / stats_b["matches"]

            q_a = stats_a["quits"] / stats_a["sessions"]
            q_b = stats_b["quits"] / stats_b["sessions"]

            distance = sqrt((w_a - w_b) ** 2 + (q_a - q_b) ** 2)

            if distance < D:

                if game_a > game_b:
                    game_a, game_b = game_b, game_a

                result.append([
                    date_a,
                    game_a,
                    game_b,
                    games[game_a][1],
                    distance
                ])

    result.sort(key=lambda row: (row[0], row[1], row[2]))

    return result


def print_results(results):

    for row in results:
        print(row)
