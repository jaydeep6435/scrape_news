"""Vercel serverless entrypoint.

Vercel's Python runtime imports this file and looks for a WSGI/ASGI callable
named `app`.

On Vercel, the import path can be rooted at `api/`, so we ensure the project
root is on `sys.path` before importing the Flask app.
"""

from __future__ import annotations

import os
import sys


PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
	sys.path.insert(0, PROJECT_ROOT)


from app import app as flask_app

app = flask_app
