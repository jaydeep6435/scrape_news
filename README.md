# Scrape News

A small Flask app that scrapes the Hacker News front page and displays stories filtered by minimum points.

## Live Demo

https://scrape-news-davb3ystc-jaydeep6435s-projects.vercel.app/

## Features

- Scrapes https://news.ycombinator.com/news
- Filters stories by `min_points` query param
- Sorts results by points (descending)

## Run Locally

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
python app.py
```

Then open:

- http://127.0.0.1:5000/
- Optional filter: http://127.0.0.1:5000/?min_points=200

## Deployment (Vercel)

This project includes a Vercel serverless entrypoint at `api/index.py` and a per-function dependency file at `api/requirements.txt`.

- `vercel.json` routes all requests to `api/index.py`
- `api/index.py` exposes the Flask WSGI callable as `app`

## Project Structure

- `app.py` — Flask routes and template rendering
- `hn.py` — scraping + parsing logic
- `templates/` — HTML templates
- `static/` — CSS
- `api/index.py` — Vercel Python serverless entrypoint
