# Movie Playlist To json

Converts [latest_movies.m3u](https://raw.githubusercontent.com/srhady/join_telegram_chennal-livesportsplay/refs/heads/main/latest_movies.m3u) into the Movie Capture JSON format.

**App URL:** `https://raw.githubusercontent.com/app501733661143-netizen/Movie-Playlist-To-json/main/movies.json`

- Fields: `id`, `title`, `details`, `img`, `link`, `date`. Duplicate links are removed.
- IDs are permanent and start at **400001** (`movie_ids.json`).
- Updates every 3 hours. If the source is down, the old file is kept.
