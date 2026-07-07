"""
============================================================
PIPELINE LAYER 1 — FETCHER
============================================================
Role: Data Engineer

Responsibility: Talk to Lobsters' public JSON endpoint and return
the RAW response data. This layer does NOT clean, validate, or
reshape anything — it just fetches and hands back what Lobsters gave us.

Why a separate layer for this?
  - If Lobsters changes their API, only this file needs to change.
  - We can test the rest of the pipeline with fake fetched data,
    without needing the internet.

ABOUT THE DATA SOURCE — lobste.rs:
Lobsters (lobste.rs) is a programming-focused link aggregator. It has
simple, public, unauthenticated JSON endpoints — no API key, no login,
no OAuth needed:

    https://lobste.rs/hottest.json   <- "hottest" front page stories
    https://lobste.rs/newest.json    <- newest submitted stories

There is no "top this month" time-window parameter — Lobsters'
"hottest" endpoint is its own ranking algorithm (a mix of score and
recency), and that's what we use here as our "top posts" source.
It's good practice to still send a descriptive User-Agent identifying
your app, even though it isn't strictly required.
============================================================
"""

import requests

USER_AGENT = "python:lobsters-top-posts-student-project:v1.0 (by /u/your_username_here)"
LOBSTERS_HOTTEST_URL = "https://lobste.rs/hottest.json"


def fetch_top_posts_raw(limit: int = 10) -> list:
    """
    Fetches the raw "hottest" stories JSON from Lobsters.

    Args:
        limit (int): How many stories we ultimately want to keep.
                     Lobsters' hottest.json always returns its full
                     front-page list (usually 25) in one response —
                     there's no `limit` query param to ask for fewer.
                     We still accept `limit` here so the function
                     signature matches how the rest of the pipeline
                     calls it; trimming to `limit` happens in Layer 2
                     (the transformer), not here.

    Returns:
        list: The raw parsed JSON response from Lobsters — a LIST of
              story dicts (there's no wrapping "data" object; Lobsters
              just returns a flat JSON array).

    Raises:
        requests.HTTPError: If Lobsters responds with an error status code.
    """
    headers = {"User-Agent": USER_AGENT}
    response = requests.get(LOBSTERS_HOTTEST_URL, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()
