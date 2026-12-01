#load csv datasets

import csv
import gzip

def load_sessions(file_path):
    sessions = []

    open_file = gzip.open if str(file_path).endswith(".gz") else open
    with open_file(file_path, "rt", encoding="utf-8", newline="") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=",")
        next(csv_reader)

        for row in csv_reader:
            row[4] = int(row[4])
            row[5] = int(row[5])
            row[6] = int(row[6])
            row[7] = int(row[7])

            row[8] = row[8] == "True"

            sessions.append(row)

    return sessions


def load_games(file_path):
    games = {}

    with open(file_path, "r", encoding="utf-8", newline="") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=",")
        next(csv_reader)

        for row in csv_reader:
            games[row[0]] = [row[1], row[2]]

    return games
