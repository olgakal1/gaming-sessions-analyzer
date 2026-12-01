# Gaming Sessions Analyzer

A Python project for analyzing gaming session data and player activity.

The program reads CSV datasets and provides different commands to calculate statistics about players, games, and gaming sessions.

## Features

- Load CSV and compressed CSV files
- Calculate average session duration per player
- Find players with the highest average playtime
- Detect consecutive early quits
- Analyze game dominance and similarities
- Generate charts for gaming statistics
- Log commands and program activity

## Technologies

- Python
- Matplotlib
- Pytest
- CSV, GZIP
- Logging

## Visualizations

The project includes four charts generated using Matplotlib.

**Total Playtime by Genre**

![Playtime](images/playtime_by_genre.png)

**Average Session Duration by Player**

![Average Duration](images/avg_duration_by_player.png)

**Quit Streaks**

![Quit Streaks](images/quit_streaks.png)

**Sessions by Genre**

![Sessions](images/sessions_by_genre.png)

## How to Run

Install the required packages:

`pip install -r requirements.txt`

Run the program:

`python main.py`

Some example commands:

| Command | Example |
|---|---|
| avg_duration | `avg_duration 30 60` |
| top_duration | `top_duration 10 Action` |
| quit_streaks | `quit_streaks 3` |
| dominance | `dominance Action` |
| iceberg | `iceberg 20 0.5 Action` |
| similar_games | `similar_games 0.98` |
| proximity_events | `proximity_events 0.02` |
| visualize | `visualize` |
| exit | `exit` |

The `visualize` command saves the charts in the `images/` folder.

## Datasets

The project includes three datasets:
- `tiny` — Small dataset for testing
- `small` — Medium-sized dataset
- `main_folder` — Large dataset with compressed session data

The application supports both CSV and GZIP files.

## Testing

Basic unit tests are included using pytest.

To run them:

`python -m pytest -v`

All 8 tests passed on the tiny dataset.

## Project Structure

- `main.py` — Main program and commands
- `analytics.py` — Data analysis functions
- `data_loader.py` — Dataset loading
- `visualizations.py` — Charts
- `logging_setup.py` — Logging configuration setup
- `tests/` — Unit tests
- `data/` — Sample dataset
- `images/` — Generated charts

