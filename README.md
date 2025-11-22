# BFF Historical Player Data Scraper

This project contains a Python script to scrape historical player data for the **Bangladesh National Football Team (BFF)** from [National Football Teams](https://national-football-teams.com).

It fetches player rosters for years ranging from **1973 to 2025** and saves the data into a CSV file.

## Features

- Scrapes player data including:
  - Name
  - Date of Birth
  - Position
  - Club
  - Matches Played
  - Goals Scored
- Handles missing data gracefully.
- Includes a delay between requests to respect the server's rate limits.
- Exports data to a structured CSV file.

## Prerequisites

- Python 3.x
- `pip` (Python package manager)

## Setup Instructions

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Create a virtual environment** (recommended):

    ```bash
    python3 -m venv venv
    ```

3.  **Activate the virtual environment**:

    - On Linux/macOS:
      ```bash
      source venv/bin/activate
      ```
    - On Windows:
      ```bash
      .\venv\Scripts\activate
      ```

4.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script using Python:

```bash
python fetch_players.py
```

The script will start fetching data year by year. You will see progress logs in the terminal:

```text
Starting scrape for 51 years...
Fetching 1973...
  Found 4 players.
Fetching 1975...
  Found 4 players.
...
Done! Data saved to bff_players_history.csv
```

## Output

The script generates a file named `bff_players_history.csv` in the same directory.

### CSV Columns:

- **Year**: The year of the squad.
- **Name**: Player's name.
- **Date of Birth**: Player's birth date (YYYY-MM-DD).
- **Position**: Player's field position (e.g., Goalkeeper, Midfielder).
- **Club**: The club the player belonged to at that time.
- **Matches**: Number of matches played in that year.
- **Goals**: Number of goals scored in that year.

## Notes

- **Rate Limiting**: The script includes a 1-second `time.sleep()` between requests to avoid overwhelming the target server.
- **Data Availability**: Some years may have no data available on the source website. The script will log "Found 0 players" for those years.
