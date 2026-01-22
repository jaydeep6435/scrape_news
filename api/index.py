"""Vercel serverless entrypoint.

Vercel's Python runtime will import this module and look for a WSGI app.
We re-export the Flask `app` from the main application module.
"""

from app import app  # noqa: F401
