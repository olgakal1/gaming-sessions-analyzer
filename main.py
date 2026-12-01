from data_loader import load_sessions, load_games
from analytics import*
from logging_setup import setup_logging
from visualizations import*


def main():
    logger = setup_logging()

    sessions_path = "data/tiny/sessions.csv"
    games_path = "data/tiny/games.csv"
    
    #sessions_path = "data/small/sessions.csv"
    #games_path = "data/small/games.csv"
    
    #sessions_path = "data/main_folder/sessions.csv.gz"
    #games_path = "data/main_folder/games.csv"

    logger.info("Program started")
    logger.info("Sessions file: %s", sessions_path)
    logger.info("Games file: %s", games_path)

    try:
        sessions = load_sessions(sessions_path)
        games = load_games(games_path)
        player_stats = build_player_stats(sessions, games)

        print("GAMING SESSIONS ANALYZER")
        print("Type 'exit' to quit.")

        while True:
            parts = input("Enter command: ").split()

            if not parts:
                logger.warning("Empty command")
                print("Warning: Empty command")
                continue

            command = parts[0]
            args = parts[1:]

            logger.info("Command: %s | Arguments: %s",
                        command, args)
            
            
            if command == "visualize":
                if args:
                    print("Warning: visualize takes no arguments")
                    continue

                plot_playtime_by_genre(sessions, games)
                plot_avg_duration_by_player(player_stats)
                plot_quit_streaks(sessions)
                plot_sessions_by_genre(sessions, games)

                logger.info("Visualizations generated")
                print("All charts saved in images/")
                continue


            if command == "exit":
                if args:
                    logger.warning("Invalid arguments for exit")
                    print("Warning: Invalid arguments")
                    continue

                print("Goodbye!")
                break

            try:
                if command == "avg_duration":
                    if len(args) != 2:
                        raise ValueError("Expected V1 V2")

                    V1 = float(args[0])
                    V2 = float(args[1])
                    results = avg_duration(player_stats, V1, V2)

                elif command == "top_duration":
                    if len(args) != 2:
                        raise ValueError("Expected K genre")

                    K = int(args[0])
                    genre = args[1]
                    results = top_duration(sessions, games, K, genre)

                elif command == "quit_streaks":
                    if len(args) != 1:
                        raise ValueError("Expected W")

                    W = int(args[0])
                    results = quit_streaks(sessions, W)

                elif command == "dominance":
                    if len(args) != 1:
                        raise ValueError("Expected genre")

                    genre = args[0]
                    results = dominance(sessions, games, genre)

                elif command == "iceberg":
                    if len(args) != 3:
                        raise ValueError("Expected K S genre")

                    K = int(args[0])
                    S = float(args[1])
                    genre = args[2]
                    results = iceberg(sessions, games, K, S, genre)

                elif command == "similar_games":
                    if len(args) != 1:
                        raise ValueError("Expected THETA")

                    THETA = float(args[0])
                    results = similar_games(sessions, games, THETA)

                elif command == "proximity_events":
                    if len(args) != 1:
                        raise ValueError("Expected D")

                    D = float(args[0])
                    results = proximity_events(sessions, games, D)

                else:
                    logger.warning("Unknown command: %s", command)
                    print("Warning: Unknown command")
                    continue

                logger.info("Number of results: %d", len(results))
                print_results(results)

            except ValueError as error:
                logger.warning("Invalid command arguments: %s", error)
                print("Warning:", error)

    finally:
        logger.info("Program ended")


if __name__ == "__main__":
    main()
